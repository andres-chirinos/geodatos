---
type: "Dataset"
title: "Erosión"
description: "El mapa presenta el tipo y el grado de erosión de los suelos, con el objeto de identificar las zonas de riesgo por erosión."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_erosion_k8xlai"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_erosion_k8xlai)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_erosion_k8xlai/metadata.json"
    title: "Metadatos de infospie:layer_erosion_k8xlai en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_erosion_k8xlai/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Erosión"
    alt_label:
      - "infospie:layer_erosion_k8xlai"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_erosion_k8xlai"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_erosion_k8xlai/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4999562
      sha256: "51d5c1268e86d5765b3ba805dc5249cc26da7f744b0ddf7f9a14b4e92cc1dec4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_erosion_k8xlai/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17735461
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_erosion_k8xlai/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1102583
      sha256: "1ea2cb146250cc5543b7320767d1114a744d00dc22a2c8760120123f96fb89a5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_erosion_k8xlai/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_erosion_k8xlai/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_erosion_k8xlai/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.040303, -22.917976, -57.697821, -14.759148]
---

# Erosión

El mapa presenta el tipo y el grado de erosión de los suelos, con el objeto de identificar las zonas de riesgo por erosión.

## Ficha técnica

- **Capa original:** `infospie:layer_erosion_k8xlai`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_erosion_k8xlai`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_erosion_k8xlai)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1081
- **Extensión WGS84:** `[-70.040303, -22.917976, -57.697821, -14.759148]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_erosion_k8xlai/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_erosion_k8xlai) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_erosion_k8xlai`).
[^metadata]: Metadatos de infospie:layer_erosion_k8xlai en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_erosion_k8xlai/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_erosion_k8xlai/datapackage.json`).
