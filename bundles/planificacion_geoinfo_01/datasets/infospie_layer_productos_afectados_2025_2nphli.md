---
type: "Dataset"
title: "Productos afectados 2025"
description: "El mapa muestra las vías de acceso afectadas por deslizamientos y otros eventos, así como los productos que eran transportados por estas rutas. (COBERTURA DE USO REFERENCIAL)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_productos_afectados_2025_2nphli"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_productos_afectados_2025_2nphli)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_productos_afectados_2025_2nphli/metadata.json"
    title: "Metadatos de infospie:layer_productos_afectados_2025_2nphli en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_productos_afectados_2025_2nphli/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Productos afectados 2025"
    alt_label:
      - "infospie:layer_productos_afectados_2025_2nphli"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_productos_afectados_2025_2nphli"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_productos_afectados_2025_2nphli/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10160
      sha256: "88ec354aa789c06616c3c8ac69a40596b52690a2c40b6967c9793e2ca98f46fa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_productos_afectados_2025_2nphli/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30868
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_productos_afectados_2025_2nphli/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25554
      sha256: "315b7c70ee5e66113ce4600a34ef18bedea1623c622c17a7804b3f4ea59a7301"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_productos_afectados_2025_2nphli/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_productos_afectados_2025_2nphli/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_productos_afectados_2025_2nphli/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.84489, -22.03289, -61.23405, -11.131388]
---

# Productos afectados 2025

El mapa muestra las vías de acceso afectadas por deslizamientos y otros eventos, así como los productos que eran transportados por estas rutas. (COBERTURA DE USO REFERENCIAL)

## Ficha técnica

- **Capa original:** `infospie:layer_productos_afectados_2025_2nphli`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_productos_afectados_2025_2nphli`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_productos_afectados_2025_2nphli)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 75
- **Extensión WGS84:** `[-68.84489, -22.03289, -61.23405, -11.131388]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_productos_afectados_2025_2nphli/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_productos_afectados_2025_2nphli) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_productos_afectados_2025_2nphli`).
[^metadata]: Metadatos de infospie:layer_productos_afectados_2025_2nphli en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_productos_afectados_2025_2nphli/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_productos_afectados_2025_2nphli/datapackage.json`).
