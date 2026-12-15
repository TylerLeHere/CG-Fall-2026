#pragma once

#include <Eigen/Core>

class VertexAttributes
{
public:
    VertexAttributes(double x = 0, double y = 0, double z = 0, double w = 1)
    {
        position << x, y, z, w;
        normal.setZero();
        color.setZero();
    }

    // Interpolates the vertex attributes
    static VertexAttributes interpolate(
        const VertexAttributes &a,
        const VertexAttributes &b,
        const VertexAttributes &c,
        const double alpha,
        const double beta,
        const double gamma)
    {
        VertexAttributes r;
        r.position = alpha * a.position + beta * b.position + gamma * c.position;
        r.normal = alpha * a.normal + beta * b.normal + gamma * c.normal;
        r.color = alpha * a.color + beta * b.color + gamma * c.color;
        return r;
    }

    Eigen::Vector4d position;
    Eigen::Vector3d normal;
    Eigen::Vector3d color;
};

class FragmentAttributes
{
public:
    FragmentAttributes(double r = 0, double g = 0, double b = 0, double a = 1)
    {
        color << r, g, b, a;
        depth = 0;
    }

    Eigen::Vector4d color;
    double depth;
};

class FrameBufferAttributes
{
public:
    FrameBufferAttributes(double r = 0, double g = 0, double b = 0, double a = 1)
    {
        color << r, g, b, a;
        depth = -2;
    }

    Eigen::Matrix<double, 4, 1> color;
    double depth;
};

class UniformAttributes
{
public:
    Eigen::Matrix4d view; // world to camera transformation
    Eigen::Matrix4d projection; // camera to canonical view transformation
    Eigen::Vector4d color; // color transformation
    Eigen::Matrix4d trafo; // object model transformatioin

    // Material
    Eigen::Vector3d diffuse_color;
    Eigen::Vector3d specular_color;
    double specular_exponent;

    // Light
    std::vector<Eigen::Vector3d> light_positions;
    std::vector<Eigen::Vector3d> light_colors;
    Eigen::Vector3d ambient_light;
};