---
type: "Dataset"
title: "Áreas Protegidas Nacionales"
description: "El mapa presenta la distribución geográfica de las áreas protegidas a nivel nacional, categorizadas y administradas por el Servicio Nacional de Áreas Protegidas. Esta representación permite visualizar con claridad la ubicación y extensión de cada área protegida, facilitando su estudio y análisis.\""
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_nacionales_1l6a5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_nacionales_1l6a5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_nacionales_1l6a5/metadata.json"
    title: "Metadatos de infospie:layer_areas_protegidas_nacionales_1l6a5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_nacionales_1l6a5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas Protegidas Nacionales"
    alt_label:
      - "infospie:layer_areas_protegidas_nacionales_1l6a5"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_nacionales_1l6a5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_nacionales_1l6a5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1580750
      sha256: "df0f3d713a5c3f3d0c125ad0a9a29cd24f8a23211f571827ab5baeb4507a1858"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_nacionales_1l6a5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4104330
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_nacionales_1l6a5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 124352
      sha256: "603c3bc1c5fee0192808e48614ceebc44997d8159a9c5759ff98a09b6ef3acbe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_nacionales_1l6a5/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_nacionales_1l6a5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_nacionales_1l6a5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.904341, -57.454202, -11.278329]
---

# Áreas Protegidas Nacionales

El mapa presenta la  distribución geográfica de las áreas protegidas a nivel nacional, categorizadas y administradas por el Servicio Nacional de Áreas Protegidas. Esta representación permite visualizar con claridad la ubicación y extensión de cada área protegida, facilitando su estudio y análisis."

## Ficha técnica

- **Capa original:** `infospie:layer_areas_protegidas_nacionales_1l6a5`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_nacionales_1l6a5`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_nacionales_1l6a5)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-69.361466, -22.904341, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_nacionales_1l6a5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_nacionales_1l6a5) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_nacionales_1l6a5`).
[^metadata]: Metadatos de infospie:layer_areas_protegidas_nacionales_1l6a5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_nacionales_1l6a5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_nacionales_1l6a5/datapackage.json`).
