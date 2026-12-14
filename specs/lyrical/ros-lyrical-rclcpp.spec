%global ros_distro       lyrical
%global pkg_name         rclcpp
%bcond fedora_fhs 0
%if %{with fedora_fhs}
# FHS layout for a possible Fedora main-repo build or reference impl (ADR 0012).
%global install_prefix   %{_prefix}
%else
# COPR default: upstream ROS 2 /opt convention.
%global install_prefix   /opt/ros/%{ros_distro}
%endif

Name:           ros-%{ros_distro}-rclcpp
Version:        32.0.7
Release:        1%{?dist}
Summary:        ROS 2 Lyrical rclcpp

License:        Apache-2.0
URL:            https://github.com/ros2-gbp/rclcpp-release
Source0:        https://github.com/ros2-gbp/rclcpp-release/archive/refs/tags/release/lyrical/rclcpp/32.0.7-1.tar.gz#/%{pkg_name}-%{version}.tar.gz


BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  python3-devel
BuildRequires:  python3-empy
BuildRequires:  ros-lyrical-ament-cmake-gen-version-h
BuildRequires:  ros-lyrical-ament-cmake-ros
BuildRequires:  ros-lyrical-ament-cmake-ros-core
BuildRequires:  ros-lyrical-ament-index-cpp
BuildRequires:  ros-lyrical-builtin-interfaces
BuildRequires:  ros-lyrical-libstatistics-collector
BuildRequires:  ros-lyrical-rcl
BuildRequires:  ros-lyrical-rcl-interfaces
BuildRequires:  ros-lyrical-rcl-logging-interface
BuildRequires:  ros-lyrical-rcl-yaml-param-parser
BuildRequires:  ros-lyrical-rcpputils
BuildRequires:  ros-lyrical-rcutils
BuildRequires:  ros-lyrical-rmw
BuildRequires:  ros-lyrical-rosgraph-msgs
BuildRequires:  ros-lyrical-rosidl-dynamic-typesupport
BuildRequires:  ros-lyrical-rosidl-runtime-c
BuildRequires:  ros-lyrical-rosidl-runtime-cpp
BuildRequires:  ros-lyrical-rosidl-typesupport-c
BuildRequires:  ros-lyrical-rosidl-typesupport-cpp
BuildRequires:  ros-lyrical-statistics-msgs
BuildRequires:  ros-lyrical-tracetools

Requires:       ros-lyrical-ament-index-cpp
Requires:       ros-lyrical-builtin-interfaces
Requires:       ros-lyrical-libstatistics-collector
Requires:       ros-lyrical-rcl
Requires:       ros-lyrical-rcl-interfaces
Requires:       ros-lyrical-rcl-logging-interface
Requires:       ros-lyrical-rcl-yaml-param-parser
Requires:       ros-lyrical-rcpputils
Requires:       ros-lyrical-rcutils
Requires:       ros-lyrical-rmw
Requires:       ros-lyrical-rosgraph-msgs
Requires:       ros-lyrical-rosidl-dynamic-typesupport
Requires:       ros-lyrical-rosidl-runtime-c
Requires:       ros-lyrical-rosidl-runtime-cpp
Requires:       ros-lyrical-rosidl-typesupport-c
Requires:       ros-lyrical-rosidl-typesupport-cpp
Requires:       ros-lyrical-statistics-msgs
Requires:       ros-lyrical-tracetools

# Hide ROS libraries from the system solver under /opt; under FHS
# (--with fedora_fhs) normal auto-provides/requires apply.
%if %{without fedora_fhs}
%global __provides_exclude_from ^%{install_prefix}/.*$
%global __requires_exclude_from ^%{install_prefix}/.*$
%endif

%description
The ROS client library in C++.

%prep
%autosetup -p1 -n rclcpp-release-release-lyrical-rclcpp-32.0.7-1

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
%{install_prefix}/include/%{pkg_name}/
%{install_prefix}/lib/lib%{pkg_name}.so*


%changelog
* Sun Dec 13 2026 Nick Schuetz <nschuetz@redhat.com> - 32.0.7-1
- Sync with upstream lyrical: 32.0.7.

* Mon Nov 30 2026 Nick Schuetz <nschuetz@redhat.com> - 32.0.4-1
- Sync with upstream lyrical: 32.0.4.

* Tue Sep 29 2026 Nick Schuetz <nschuetz@redhat.com> - 32.0.3-1
- Sync with upstream lyrical: 32.0.3.

* Tue Aug 25 2026 Nick Schuetz <nschuetz@redhat.com> - 32.0.2-1
- Sync with upstream lyrical: 32.0.2.

* Mon Jul 27 2026 Nick Schuetz <nschuetz@redhat.com> - 32.0.1-1
- Sync with upstream lyrical: 32.0.1.

* Tue Jun 02 2026 Nick Schuetz <nschuetz@redhat.com> - 32.0.0-1
- Initial Fedora COPR build for ROS 2 Lyrical.
