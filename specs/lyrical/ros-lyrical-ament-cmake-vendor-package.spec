%global ros_distro       lyrical
%global pkg_name         ament_cmake_vendor_package
%bcond fedora_fhs 0
%if %{with fedora_fhs}
# FHS layout for a possible Fedora main-repo build or reference impl (ADR 0012).
%global install_prefix   %{_prefix}
%else
# COPR default: upstream ROS 2 /opt convention.
%global install_prefix   /opt/ros/%{ros_distro}
%endif

Name:           ros-%{ros_distro}-ament-cmake-vendor-package
Version:        2.8.10
Release:        1%{?dist}
Summary:        ROS 2 Lyrical ament_cmake_vendor_package

License:        Apache-2.0
URL:            https://github.com/ament/ament_cmake
Source0:        https://github.com/ament/ament_cmake/archive/refs/tags/2.8.10.tar.gz#/%{pkg_name}-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  python3-devel
BuildRequires:  ros-lyrical-ament-cmake-core
BuildRequires:  ros-lyrical-ament-cmake-export-dependencies

Requires:       git
Requires:       python3-vcstool
# vcstool imports pkg_resources, which Fedora 45+ ships as a separate
# python3-pkg-resources package (setuptools 83 no longer carries it) and
# python3-vcstool does not require it. Every vendor package (gz_*_vendor,
# rviz_ogre_vendor, spdlog_vendor) runs vcs during its build, so pull it in
# here. Fedora 44 and CentOS Stream 10 still get pkg_resources from setuptools.
%if 0%{?fedora} >= 45
Requires:       python3-pkg-resources
%endif
Requires:       ros-lyrical-ament-cmake-core
Requires:       ros-lyrical-ament-cmake-export-dependencies

# Hide ROS libraries from the system solver under /opt; under FHS
# (--with fedora_fhs) normal auto-provides/requires apply.
%if %{without fedora_fhs}
%global __provides_exclude_from ^%{install_prefix}/.*$
%global __requires_exclude_from ^%{install_prefix}/.*$
%endif

%description
Macros for maintaining a 'vendor' package.

%prep
%autosetup -p1 -n ament_cmake-2.8.10

%build
# Make our previously-installed ROS Python packages discoverable to CMake's
# execute_process invocations of python3.
export PYTHONPATH=%{install_prefix}/lib/python%{python3_version}/site-packages${PYTHONPATH:+:$PYTHONPATH}
pushd ament_cmake_vendor_package > /dev/null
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
popd > /dev/null


%install
export PYTHONPATH=%{install_prefix}/lib/python%{python3_version}/site-packages${PYTHONPATH:+:$PYTHONPATH}
pushd ament_cmake_vendor_package > /dev/null
%cmake_install
popd > /dev/null


%check
export PYTHONPATH=%{install_prefix}/lib/python%{python3_version}/site-packages${PYTHONPATH:+:$PYTHONPATH}
echo 'tests skipped (see CLAUDE.md / packages.yaml)'

%files
%license LICENSE
# (no CHANGELOG.rst in source tree)
# TODO: review the file list against the build's "Installing:" log lines; the
# generator emits the conventional ament_cmake set but specific packages may
# need additions or trimming.
%{install_prefix}/share/%{pkg_name}/
# Sentinels: ament_index/resource_index/<index>/<pkg>. Glob covers
# packages/, package_run_dependencies/, parent_prefix_path/, and any
# member_of_group entries (rosidl_runtime_packages, etc.).
%{install_prefix}/share/ament_index/resource_index/*/%{pkg_name}


%changelog
* Sun Dec 13 2026 Nick Schuetz <nschuetz@redhat.com> - 2.8.10-1
- Sync with upstream lyrical: 2.8.10.

* Sun Oct 25 2026 Nick Schuetz <nschuetz@redhat.com> - 2.8.9-1
- Sync with upstream lyrical: 2.8.9.

* Thu Oct 09 2026 Nick Schuetz <nschuetz@redhat.com> - 2.8.8-2
- Require python3-pkg-resources on Fedora 45+. vcstool needs pkg_resources,
  which setuptools 83 no longer ships and python3-vcstool does not require.

* Tue Aug 25 2026 Nick Schuetz <nschuetz@redhat.com> - 2.8.8-1
- Sync with upstream lyrical: 2.8.8.

* Tue Jun 02 2026 Nick Schuetz <nschuetz@redhat.com> - 2.8.7-1
- Initial Fedora COPR build for ROS 2 Lyrical.
