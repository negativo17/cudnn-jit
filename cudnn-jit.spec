%global         debug_package %{nil}
%global         __strip /bin/true
%global         _missing_build_ids_terminate_build 0
%global         _build_id_links none
%global         cuda_version 13

Name:           cudnn-jit
Version:        9.29.0.40
Release:        1%{?dist}
Summary:        NVIDIA CUDA Deep Neural Network library (cuDNN), JIT only
License:        NVIDIA Software Development Kit
URL:            https://developer.nvidia.com/cudnn
ExclusiveArch:  x86_64 aarch64

Source0:        https://developer.download.nvidia.com/compute/cudnn/redist/cudnn_jit/linux-x86_64/cudnn_jit-linux-x86_64-%{version}_cuda%{cuda_version}-archive.tar.xz
Source1:        https://developer.download.nvidia.com/compute/cudnn/redist/cudnn_jit/linux-sbsa/cudnn_jit-linux-sbsa-%{version}_cuda%{cuda_version}-archive.tar.xz

# Same libraries as a subset of cudnn
Conflicts:      cudnn
Conflicts:      cuda-cudnn

%description
The NVIDIA CUDA Deep Neural Network library (cuDNN) is a GPU-accelerated
library of primitives for deep neural networks. cuDNN provides highly tuned
implementations for standard routines such as forward and backward convolution,
pooling, normalization, and activation layers. cuDNN is part of the NVIDIA Deep
Learning SDK.

This is a reduced variant of cuDNN that contains only the graph API and the
runtime compiled (JIT) engines, without the precompiled engines.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       cuda%{?_isa} >= 1:%{cuda_version}
Conflicts:      cudnn-devel
Conflicts:      cuda-cudnn-devel

%description    devel
The %{name}-devel package contains libraries and header files for developing
applications that use %{name}.

%prep
%ifarch x86_64
%setup -q -n cudnn_jit-linux-x86_64-%{version}_cuda%{cuda_version}-archive
%endif

%ifarch aarch64
%setup -q -T -b 1 -n cudnn_jit-linux-sbsa-%{version}_cuda%{cuda_version}-archive
%endif

%install
mkdir -p %{buildroot}%{_libdir}
cp -a lib/*.so* %{buildroot}%{_libdir}/
chmod 755 %{buildroot}%{_libdir}/*.so*

mkdir -p %{buildroot}%{_includedir}
cp -a include/* %{buildroot}%{_includedir}/
chmod 644 %{buildroot}%{_includedir}/*

%files
%license LICENSE
%{_libdir}/libcudnn.so.*
%{_libdir}/libcudnn_engines_runtime_compiled.so.*
%{_libdir}/libcudnn_graph.so.*

%files devel
%{_includedir}/cudnn*
%{_libdir}/libcudnn.so
%{_libdir}/libcudnn_engines_runtime_compiled.so
%{_libdir}/libcudnn_graph.so

%changelog
* Fri Dec 11 2026 Simone Caronni <negativo17@gmail.com> - 9.29.0.40-1
- Update to 9.29.0.40.

* Sun Nov 29 2026 Simone Caronni <negativo17@gmail.com> - 9.28.1.4-1
- First build.
