---
type: "Dataset"
title: "Cuencas intervenidas proyectos GIRH-MIC"
description: "Cuencas hidrográficas donde se han implementado acciones específicas de Gestión Integrada de Recursos Hídricos (GIRH) y Manejo Integral de Cuencas (MIC). para el informe MED 2023"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g/metadata.json"
    title: "Metadatos de infospie:layer_cuencas_intervenidas_proyectos_girhmic_fgb2g en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas intervenidas proyectos GIRH-MIC"
    alt_label:
      - "infospie:layer_cuencas_intervenidas_proyectos_girhmic_fgb2g"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1816280
      sha256: "bab9f21d01afbaefbbda6010c6cb0a5cf2fcded7791eb97c783bd232aca8af9c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4648401
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 86691
      sha256: "3e0546a94cec37618abe0e60d434fd7f72d8ab89dd9ee2af7d1eb93123bc62b6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.330132, -21.993947, -63.143565, -10.219512]
---

# Cuencas intervenidas proyectos GIRH-MIC

Cuencas hidrográficas donde se han implementado acciones específicas de Gestión Integrada de Recursos Hídricos (GIRH) y Manejo Integral de Cuencas (MIC). para el informe MED 2023

## Ficha técnica

- **Capa original:** `infospie:layer_cuencas_intervenidas_proyectos_girhmic_fgb2g`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 146
- **Extensión WGS84:** `[-69.330132, -21.993947, -63.143565, -10.219512]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g`).
[^metadata]: Metadatos de infospie:layer_cuencas_intervenidas_proyectos_girhmic_fgb2g en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_intervenidas_proyectos_girhmic_fgb2g/datapackage.json`).
