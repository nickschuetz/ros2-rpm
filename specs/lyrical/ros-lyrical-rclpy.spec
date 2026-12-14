%global ros_distro       lyrical
%global pkg_name         rclpy
%global debug_package %{nil}
%bcond fedora_fhs 0
%if %{with fedora_fhs}
# FHS layout for a possible Fedora main-repo build or reference impl (ADR 0012).
%global install_prefix   %{_prefix}
%else
# COPR default: upstream ROS 2 /opt convention.
%global install_prefix   /opt/ros/%{ros_distro}
%endif

Name:           ros-%{ros_distro}-rclpy
Version:        10.0.12
Release:        1%{?dist}
Summary:        ROS 2 Lyrical rclpy

License:        Apache-2.0
URL:            https://github.com/ros2-gbp/rclpy-release
Source0:        https://github.com/ros2-gbp/rclpy-release/archive/refs/tags/release/lyrical/rclpy/10.0.12-1.tar.gz#/%{pkg_name}-%{version}.tar.gz


BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  pybind11-devel
BuildRequires:  python3-devel
BuildRequires:  ros-lyrical-ament-cmake
BuildRequires:  ros-lyrical-lifecycle-msgs
BuildRequires:  ros-lyrical-rcl
BuildRequires:  ros-lyrical-rcl-action
BuildRequires:  ros-lyrical-rcl-interfaces
BuildRequires:  ros-lyrical-rcl-lifecycle
BuildRequires:  ros-lyrical-rcl-logging-interface
BuildRequires:  ros-lyrical-rcl-yaml-param-parser
BuildRequires:  ros-lyrical-rcpputils
BuildRequires:  ros-lyrical-rcutils
BuildRequires:  ros-lyrical-rmw
BuildRequires:  ros-lyrical-rmw-implementation
BuildRequires:  ros-lyrical-rmw-implementation-cmake
BuildRequires:  ros-lyrical-rosidl-runtime-c
BuildRequires:  ros-lyrical-type-description-interfaces

Requires:       python3-PyYAML
Requires:       python3-typing-extensions
Requires:       ros-lyrical-action-msgs
Requires:       ros-lyrical-ament-index-python
Requires:       ros-lyrical-builtin-interfaces
Requires:       ros-lyrical-lifecycle-msgs
Requires:       ros-lyrical-rcl
Requires:       ros-lyrical-rcl-action
Requires:       ros-lyrical-rcl-interfaces
Requires:       ros-lyrical-rcl-lifecycle
Requires:       ros-lyrical-rcl-logging-interface
Requires:       ros-lyrical-rcl-yaml-param-parser
Requires:       ros-lyrical-rcpputils
Requires:       ros-lyrical-rcutils
Requires:       ros-lyrical-rmw
Requires:       ros-lyrical-rmw-implementation
Requires:       ros-lyrical-rosgraph-msgs
Requires:       ros-lyrical-rosidl-pycommon
Requires:       ros-lyrical-rosidl-runtime-c
Requires:       ros-lyrical-rpyutils
Requires:       ros-lyrical-service-msgs
Requires:       ros-lyrical-type-description-interfaces
Requires:       ros-lyrical-unique-identifier-msgs

# Hide ROS libraries from the system solver under /opt; under FHS
# (--with fedora_fhs) normal auto-provides/requires apply.
%if %{without fedora_fhs}
%global __provides_exclude_from ^%{install_prefix}/.*$
%global __requires_exclude_from ^%{install_prefix}/.*$
%endif

%description
Package containing the Python client.

%prep
%autosetup -p1 -n rclpy-release-release-lyrical-rclpy-10.0.12-1

%build
# Make our previously-installed ROS Python packages discoverable to CMake's
# execute_process invocations of python3.
export PYTHONPATH=%{install_prefix}/lib/python%{python3_version}/site-packages${PYTHONPATH:+:$PYTHONPATH}
%cmake \
    -DCMAKE_INSTALL_PREFIX=%{install_prefix} \
    -DAMENT_PREFIX_PATH=%{install_prefix} \
    -DCMAKE_PREFIX_PATH=%{install_prefix} \
    -DCMAKE_INSTALL_INCLUDEDIR=include \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_INSTALL_BINDIR=bin \
    -DCMAKE_INSTALL_DATADIR=share \
    -DCMAKE_INSTALL_SYSCONFDIR=etc \
    -DINCLUDE_INSTALL_DIR=%{install_prefix}/include \
    -DLIB_INSTALL_DIR=%{install_prefix}/lib \
    -DSYSCONF_INSTALL_DIR=%{install_prefix}/etc \
    -DSHARE_INSTALL_PREFIX=%{install_prefix}/share \
    -DSETUPTOOLS_DEB_LAYOUT=OFF -DBUILD_TESTING=OFF
%cmake_build


%install
export PYTHONPATH=%{install_prefix}/lib/python%{python3_version}/site-packages${PYTHONPATH:+:$PYTHONPATH}
%cmake_install


%check
export PYTHONPATH=%{install_prefix}/lib/python%{python3_version}/site-packages${PYTHONPATH:+:$PYTHONPATH}
echo 'tests skipped (see CLAUDE.md / packages.yaml)'

%files
# (no LICENSE file in source tree; see package.xml <license>)
%doc CHANGELOG.rst
# TODO: review the file list against the build's "Installing:" log lines; the
# generator emits the conventional ament_cmake set but specific packages may
# need additions or trimming.
%{install_prefix}/share/%{pkg_name}/
# Sentinels: ament_index/resource_index/<index>/<pkg>. Glob covers
# packages/, package_run_dependencies/, parent_prefix_path/, and any
# member_of_group entries (rosidl_runtime_packages, etc.).
%{install_prefix}/share/ament_index/resource_index/*/%{pkg_name}
%{install_prefix}/lib/python%{python3_version}/site-packages/%{pkg_name}/
%{install_prefix}/lib/python%{python3_version}/site-packages/%{pkg_name}-%{version}-py%{python3_version}.egg-info/
# rclpy is a Python package with a pybind11 C extension; the .so lives inside
# site-packages/rclpy/ as _rclpy_pybind11.cpython-*.so, not at lib/lib*.so.


%changelog
* Sun Dec 13 2026 Nick Schuetz <nschuetz@redhat.com> - 10.0.12-1
- Sync with upstream lyrical: 10.0.12.

* Tue Sep 29 2026 Nick Schuetz <nschuetz@redhat.com> - 10.0.11-1
- Sync with upstream lyrical: 10.0.11.

* Tue Jun 02 2026 Nick Schuetz <nschuetz@redhat.com> - 10.0.10-1
- Initial Fedora COPR build for ROS 2 Lyrical.
