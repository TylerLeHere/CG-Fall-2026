// C++ include
#include <iostream>
#include <string>
#include <vector>

// Utilities for the Assignment
#include "raster.h"

#include <gif.h>
#include <fstream>

#include <Eigen/Geometry>
// Image writing library
#define STB_IMAGE_WRITE_IMPLEMENTATION // Do not include this line twice in your project!
#include "stb_image_write.h"

using namespace std;
using namespace Eigen;

// Image height
const int H = 480;

// Camera settings
const double near_plane = 1.5; // AKA focal length
const double far_plane = near_plane * 100;
const double field_of_view = 0.7854; // 45 degrees
const double aspect_ratio = 1.5;
const bool is_perspective = true;
const Vector3d camera_position(0, 0, 3);
const Vector3d camera_gaze(0, 0, -1);
const Vector3d camera_top(0, 1, 0);

// Object
const std::string data_dir = DATA_DIR;
const std::string mesh_filename(data_dir + "bunny.off");
MatrixXd vertices; // n x 3 matrix (n points)
MatrixXi facets;   // m x 3 matrix (m triangles)

// Material for the object
const Vector3d obj_diffuse_color(0.5, 0.5, 0.5);
const Vector3d obj_specular_color(0.2, 0.2, 0.2);
const double obj_specular_exponent = 256.0;

// Lights
std::vector<Vector3d> light_positions;
std::vector<Vector3d> light_colors;
// Ambient light
const Vector3d ambient_light(0.3, 0.3, 0.3);

// Fills the different arrays
void setup_scene()
{
    // Loads file
    std::ifstream in(mesh_filename);
    if (!in.good())
    {
        std::cerr << "Invalid file " << mesh_filename << std::endl;
        exit(1);
    }
    std::string token;
    in >> token;
    int nv, nf, ne;
    in >> nv >> nf >> ne;
    vertices.resize(nv, 3);
    facets.resize(nf, 3);
    for (int i = 0; i < nv; ++i)
    {
        in >> vertices(i, 0) >> vertices(i, 1) >> vertices(i, 2);
    }
    for (int i = 0; i < nf; ++i)
    {
        int s;
        in >> s >> facets(i, 0) >> facets(i, 1) >> facets(i, 2);
        assert(s == 3);
    }

    // Lights
    light_positions.emplace_back(8, 8, 0);
    light_colors.emplace_back(16, 16, 16);

    light_positions.emplace_back(6, -8, 0);
    light_colors.emplace_back(16, 16, 16);

    light_positions.emplace_back(4, 8, 0);
    light_colors.emplace_back(16, 16, 16);

    light_positions.emplace_back(2, -8, 0);
    light_colors.emplace_back(16, 16, 16);

    light_positions.emplace_back(0, 8, 0);
    light_colors.emplace_back(16, 16, 16);

    light_positions.emplace_back(-2, -8, 0);
    light_colors.emplace_back(16, 16, 16);

    light_positions.emplace_back(-4, 8, 0);
    light_colors.emplace_back(16, 16, 16);
}

void build_uniform(UniformAttributes &uniform)
{
    // TODO: setup uniform
    uniform.color << 1, 0 ,0, 1;

    // TODO: setup camera, compute w, u, v
    const Vector3d w = -camera_gaze.normalized();
    const Vector3d u = camera_top.cross(w).normalized();
    const Vector3d v = w.cross(u);

    Matrix4d cam_to_world;
    cam_to_world << u[0], v[0], w[0], camera_position(0),
                    u[1], v[1], w[1], camera_position(1),
                    u[2], v[2], w[2], camera_position(2),
                    0, 0, 0, 1;
    uniform.view = cam_to_world.inverse();

    // Material
    uniform.diffuse_color = obj_diffuse_color;
    uniform.specular_color = obj_specular_color;
    uniform.specular_exponent = obj_specular_exponent;

    // Lights
    uniform.ambient_light = ambient_light;
    uniform.light_colors = light_colors;
    for (const Vector3d &light_pos : light_positions)
    {
        const Vector4d light_camera = uniform.view * light_pos.homogeneous();
        uniform.light_positions.push_back(light_camera.head<3>());
    }

    // Viewing box
    const double n = -near_plane;
    const double f = -far_plane;
    const double t = near_plane * tan(field_of_view / 2.0);
    const double b = -t;
    const double r = t * aspect_ratio;
    const double l = -r;

    Matrix4d ortho;
    ortho << 2 / (r - l), 0, 0, -(r + l) / (r - l),
             0, 2 / (t - b), 0, -(t + b) / (t - b),
             0, 0, 2 / (n - f), -(n + f) / (n - f),
             0, 0, 0, 1;

    Matrix4d P;
    if (is_perspective)
    {
        P << n, 0, 0, 0,
             0, n, 0, 0,
             0, 0, n + f, -n * f,
             0, 0, 1, 0;
        uniform.projection = ortho * P;
    }
    else
    {
        uniform.projection = ortho;
    }
}

void simple_render(Eigen::Matrix<FrameBufferAttributes, Eigen::Dynamic, Eigen::Dynamic> &frameBuffer)
{
    // Start from a black image
    frameBuffer.setConstant(FrameBufferAttributes());
    UniformAttributes uniform;
    build_uniform(uniform);
    Program program;

    program.VertexShader = [](const VertexAttributes &va, const UniformAttributes &uniform)
    {
        // TODO: fill the shader
        VertexAttributes out;
        out.position = uniform.projection * uniform.view * va.position;
        out.position /= out.position(3); // Homogeneous division
        return out;
    };

    program.FragmentShader = [](const VertexAttributes &va, const UniformAttributes &uniform)
    {
        // TODO: fill the shader
        return FragmentAttributes(uniform.color(0), uniform.color(1), uniform.color(2), uniform.color(3));
    };

    program.BlendingShader = [](const FragmentAttributes &fa, const FrameBufferAttributes &previous)
    {
        // TODO: fill the shader
        return FrameBufferAttributes(fa.color[0], fa.color[1], fa.color[2], fa.color[3]);
    };

    // TODO: build the vertex attributes from vertices and facets
    std::vector<VertexAttributes> vertex_attributes;
    for (int i = 0; i < facets.rows(); ++i)
    {
        for (int j = 0; j < 3; ++j)
        {
            const int id = facets(i, j);
            vertex_attributes.emplace_back(vertices(id, 0), vertices(id, 1), vertices(id, 2));

        }
    }
    rasterize_triangles(program, uniform, vertex_attributes, frameBuffer);
}

Matrix4d compute_rotation(const double alpha)
{
    // TODO: Compute the rotation matrix of angle alpha on the y axis around the object barycenter
    const Vector3d c = vertices.colwise().mean().transpose();

    Matrix4d rot = Matrix4d::Identity();
    rot(0, 0) = cos(alpha);
    rot(0, 2) = sin(alpha);
    rot(2, 0) = -sin(alpha);
    rot(2, 2) = cos(alpha);

    Matrix4d to_origin = Matrix4d::Identity();
    to_origin.block<3, 1>(0, 3) = -c;

    Matrix4d back = Matrix4d::Identity();
    back.block<3, 1>(0, 3) = c;

    return back * rot * to_origin;
}

void wireframe_render(const double alpha, Eigen::Matrix<FrameBufferAttributes, Eigen::Dynamic, Eigen::Dynamic> &frameBuffer)
{
    frameBuffer.setConstant(FrameBufferAttributes());
    UniformAttributes uniform;
    build_uniform(uniform);
    Program program;

    Matrix4d trafo = compute_rotation(alpha);
    uniform.trafo = trafo; // Applying the vertex shader

    program.VertexShader = [](const VertexAttributes &va, const UniformAttributes &uniform)
    {
        VertexAttributes out;
            out.position = uniform.projection * uniform.view * uniform.trafo * va.position;
            out.position /= out.position(3); // Homogeneous division

        return out;
    };

    program.FragmentShader = [](const VertexAttributes &va, const UniformAttributes &uniform)
    {
        return FragmentAttributes(uniform.color(0), uniform.color(1), uniform.color(2), uniform.color(3));
    };

    program.BlendingShader = [](const FragmentAttributes &fa, const FrameBufferAttributes &previous)
    {
        if(fa.depth <= previous.depth){
            return previous;
        }
        return FrameBufferAttributes(fa.color[0], fa.color[1], fa.color[2], fa.color[3]);
    };

    std::vector<VertexAttributes> vertex_attributes;


    for (int i = 0; i < facets.rows(); ++i)
    {
        for (int j = 0; j < 3; ++j)
        {
            const int id1 = facets(i, j);
            const int id2 = facets(i, (j + 1) % 3); // Wrap around to the first vertex
            vertex_attributes.emplace_back(vertices(id1, 0), vertices(id1, 1), vertices(id1, 2));
            vertex_attributes.emplace_back(vertices(id2, 0), vertices(id2, 1), vertices(id2, 2));
        }
    }

    rasterize_lines(program, uniform, vertex_attributes, 0.5, frameBuffer);
}

void get_shading_program(Program &program)
{
    program.VertexShader = [](const VertexAttributes &va, const UniformAttributes &uniform)
    {
        // Transofrm position and normal in camera space
        const Vector4d position = uniform.view * uniform.trafo * va.position ;
        const Vector3d p = position.head<3>();
        // Transform the normal 
        const Vector3d N = (uniform.view.block<3, 3>(0, 0) * uniform.trafo.block<3, 3>(0, 0) * va.normal).normalized();
        // Direction to the camera
        Vector3d V(0,0,1);
        if(is_perspective)
        {
            V = -p.normalized();
        }

        // Same lighting as the ray tracker
        Vector3d color = uniform.ambient_light;
        for (size_t i = 0; i < uniform.light_positions.size(); ++i)
        {
            const Vector3d D = uniform.light_positions[i] - p;
            const Vector3d L = D.normalized();
            const Vector3d H = (L + V).normalized();

            const Vector3d diffuse = uniform.diffuse_color * std::max(L.dot(N), 0.0);
            const Vector3d specular = uniform.specular_color * std::pow(std::max(N.dot(H), 0.0), uniform.specular_exponent);
            color += (diffuse + specular).cwiseProduct(uniform.light_colors[i]) / D.squaredNorm();
        
        }
        VertexAttributes out;
        out.position = uniform.projection * position;
        out.position /= out.position(3); // Homogeneous division
        out.normal = N;
        out.color = color;
        return out;
    };

    program.FragmentShader = [](const VertexAttributes &va, const UniformAttributes &uniform)
    {
        // Must stay between 0 and 1
        const Vector3d c = va.color.cwiseMin(1.0);
        FragmentAttributes out(c(0), c(1), c(2));
        out.depth = va.position(2);
        return out;
    };

    program.BlendingShader = [](const FragmentAttributes &fa, const FrameBufferAttributes &previous)
    {
        
        if(fa.depth <= previous.depth){
            return previous;
        }
        FrameBufferAttributes out(fa.color[0], fa.color[1], fa.color[2], fa.color[3]);
        out.depth = fa.depth;
        return out;

    };
}

Vector3d face_normal(const int i){
    const Vector3d a = vertices.row(facets(i, 0));
    const Vector3d b = vertices.row(facets(i, 1));
    const Vector3d c = vertices.row(facets(i, 2));
    return (b - a).cross(c - a).normalized();
}

void flat_shading(const double alpha, Eigen::Matrix<FrameBufferAttributes, Eigen::Dynamic, Eigen::Dynamic> &frameBuffer)
{
    frameBuffer.setConstant(FrameBufferAttributes());
    UniformAttributes uniform;
    build_uniform(uniform);
    Program program;
    get_shading_program(program);
    Eigen::Matrix4d trafo = compute_rotation(alpha);
    uniform.trafo = trafo; // Applying the vertex shader

    std::vector<VertexAttributes> vertex_attributes;

    for(int i = 0; i < facets.rows(); ++i)
    {
        const Vector3d N = face_normal(i);
        for (int j = 0; j < 3; ++j)
        {
            const int id = facets(i, j);
            VertexAttributes va(vertices(id, 0), vertices(id, 1), vertices(id, 2));
            va.normal = N;
            vertex_attributes.push_back(va);
        }
    }

    rasterize_triangles(program, uniform, vertex_attributes, frameBuffer);
}

void pv_shading(const double alpha, Eigen::Matrix<FrameBufferAttributes, Eigen::Dynamic, Eigen::Dynamic> &frameBuffer)
{
    frameBuffer.setConstant(FrameBufferAttributes());
    UniformAttributes uniform;
    build_uniform(uniform);
    Program program;
    get_shading_program(program);

    Eigen::Matrix4d trafo = compute_rotation(alpha);
    uniform.trafo = trafo; // Applying the vertex shader


    // Add each face normat to the 3 vertices, and then normalize
    MatrixXd vertex_normals = MatrixXd::Zero(vertices.rows(), 3);
    for (int i = 0; i < facets.rows(); ++i)
    {
        const Vector3d N = face_normal(i);
        for (int j = 0; j < 3; ++j)
        {
            vertex_normals.row(facets(i, j)) += N.transpose();
        }
    }
    // Normalize the vertex normals
    vertex_normals.rowwise().normalize();
    std::vector<VertexAttributes> vertex_attributes;

    for (int i = 0; i < facets.rows(); ++i)
    {
        for (int j = 0; j < 3; ++j)
        {
            const int id = facets(i, j);
            VertexAttributes va(vertices(id, 0), vertices(id, 1), vertices(id, 2));
            va.normal = vertex_normals.row(id).transpose();
            vertex_attributes.push_back(va);
        }
    }
    rasterize_triangles(program, uniform, vertex_attributes, frameBuffer);
}

int main(int argc, char *argv[])
{
    setup_scene();

    int W = H * aspect_ratio;
    Eigen::Matrix<FrameBufferAttributes, Eigen::Dynamic, Eigen::Dynamic> frameBuffer(W, H);
    vector<uint8_t> image;

    simple_render(frameBuffer);
    framebuffer_to_uint8(frameBuffer, image);
    stbi_write_png("simple.png", frameBuffer.rows(), frameBuffer.cols(), 4, image.data(), frameBuffer.rows() * 4);

    wireframe_render(0, frameBuffer);
    framebuffer_to_uint8(frameBuffer, image);
    stbi_write_png("wireframe.png", frameBuffer.rows(), frameBuffer.cols(), 4, image.data(), frameBuffer.rows() * 4);

    flat_shading(0, frameBuffer);
    framebuffer_to_uint8(frameBuffer, image);
    stbi_write_png("flat_shading.png", frameBuffer.rows(), frameBuffer.cols(), 4, image.data(), frameBuffer.rows() * 4);

    pv_shading(0, frameBuffer);
    framebuffer_to_uint8(frameBuffer, image);
    stbi_write_png("pv_shading.png", frameBuffer.rows(), frameBuffer.cols(), 4, image.data(), frameBuffer.rows() * 4);

    // TODO: add the animation
    const int num_frames = 20;
    const int delay = 25;
    auto save_gif = [&](const std::string &filename, void(*render)(double, decltype(frameBuffer)&))
    {
        GifWriter gif_writer;
        GifBegin(&gif_writer, filename.c_str(), frameBuffer.rows(), frameBuffer.cols(), delay);
        for (int i = 0; i < num_frames; ++i)
        {
            const double alpha = 2 * M_PI * i / num_frames;
            render(alpha, frameBuffer);
            framebuffer_to_uint8(frameBuffer, image);
            GifWriteFrame(&gif_writer, image.data(), frameBuffer.rows(), frameBuffer.cols(), delay);
        }
        GifEnd(&gif_writer);
    };

    save_gif("wireframe.gif", wireframe_render);
    save_gif("flat_shading.gif", flat_shading);
    save_gif("pv_shading.gif", pv_shading);

    return 0;
}
