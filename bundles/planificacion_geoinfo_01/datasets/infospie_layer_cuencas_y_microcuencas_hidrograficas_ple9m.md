---
type: "Dataset"
title: "Cuencas y Microcuencas Hidrográficas"
description: "El mapa muestra la cobertura de unidades hidrográficas correspondientes a cuencas y microcuencas organizadas jerárquicamente mediante niveles hidrográficos."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m/metadata.json"
    title: "Metadatos de infospie:layer_cuencas_y_microcuencas_hidrograficas_ple9m en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas y Microcuencas Hidrográficas"
    alt_label:
      - "infospie:layer_cuencas_y_microcuencas_hidrograficas_ple9m"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 66423747
      sha256: "2a134f0cf86f9c9ece116b791838c822dfee469ae76a7bb21fd7ac489a0ab355"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 232359883
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 11713899
      sha256: "16af9807b7edce97d2a4320a03f7d60b3ea076fe83ec0221e6d5dd72384e534d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.898048, -57.454434, -9.669633]
---

# Cuencas y Microcuencas Hidrográficas

El mapa muestra la cobertura de unidades hidrográficas correspondientes a cuencas y microcuencas organizadas jerárquicamente mediante niveles hidrográficos.

## Ficha técnica

- **Capa original:** `infospie:layer_cuencas_y_microcuencas_hidrograficas_ple9m`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m)[^archive]
- **Fecha de archivado:** `2026-05-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3819
- **Extensión WGS84:** `[-69.644412, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m`).
[^metadata]: Metadatos de infospie:layer_cuencas_y_microcuencas_hidrograficas_ple9m en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_y_microcuencas_hidrograficas_ple9m/datapackage.json`).
