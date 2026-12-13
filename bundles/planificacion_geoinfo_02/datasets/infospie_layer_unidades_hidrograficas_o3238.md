---
type: "Dataset"
title: "Unidades Hidrograficas"
description: "Se presenta la delimitación de unidades Hidrográficas Delimitadas a nivel 5 según la metodología Pfafstetter en el territorio nacional"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_o3238"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_o3238)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_o3238/metadata.json"
    title: "Metadatos de infospie:layer_unidades_hidrograficas_o3238 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_o3238/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Hidrograficas"
    alt_label:
      - "infospie:layer_unidades_hidrograficas_o3238"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_o3238"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_o3238/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 65619241
      sha256: "0e435e06b7caf101491499cb2ca342140a9964d00c47bf45e24d57c5cfd3135c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_o3238/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 230337662
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_o3238/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 11903843
      sha256: "c5df9bfd5ac4fcf35907a70a408de84a65150542d56b52396a7c11130a157afb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_o3238/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_o3238/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_o3238/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Unidades Hidrograficas

Se presenta la delimitación de unidades Hidrográficas Delimitadas a nivel 5 según la metodología Pfafstetter en el territorio nacional

## Ficha técnica

- **Capa original:** `infospie:layer_unidades_hidrograficas_o3238`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_o3238`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_o3238)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4171
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_o3238/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_o3238) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_o3238`).
[^metadata]: Metadatos de infospie:layer_unidades_hidrograficas_o3238 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_o3238/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_o3238/datapackage.json`).
