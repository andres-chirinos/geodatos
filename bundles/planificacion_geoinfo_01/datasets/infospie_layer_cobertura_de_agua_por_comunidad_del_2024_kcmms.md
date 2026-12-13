---
type: "Dataset"
title: "Cobertura de agua por comunidad del 2024"
description: "El mapa de cobertura de agua a nivel de comunidad al mes de abril de 2024, presenta la proporción de población que tiene acceso a una fuente mejorada de agua. Es decir, aquella que tiene conexión domiciliaria, pileta pública, pozo perforado con bomba o cosecha de agua de lluvia. Adicionalmente en e…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_de_agua_por_comunidad_del_2024_kcmms en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de agua por comunidad del 2024"
    alt_label:
      - "infospie:layer_cobertura_de_agua_por_comunidad_del_2024_kcmms"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1060642
      sha256: "428195ab6701e73d3f84b24fbf3a4c0dacbd573212aef2bbc0c04a160fa3ee33"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6984964
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 486022
      sha256: "a287b5c7353b1da19d25e5637d669cc081cc3af8a6c8a34ab3e5d095ada742f2"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.834184]
---

# Cobertura de agua por comunidad del 2024

El mapa de cobertura de agua a nivel de comunidad al mes de abril de 2024, presenta la proporción de población que tiene acceso a una fuente mejorada de agua. Es decir, aquella que tiene conexión domiciliaria, pileta pública, pozo perforado con bomba o cosecha de agua de lluvia. Adicionalmente en el área rural, se toma en cuenta, a los manantiales protegidos y pozos excavados con bomba.

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_de_agua_por_comunidad_del_2024_kcmms`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19419
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.834184]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms`).
[^metadata]: Metadatos de infospie:layer_cobertura_de_agua_por_comunidad_del_2024_kcmms en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2024_kcmms/datapackage.json`).
