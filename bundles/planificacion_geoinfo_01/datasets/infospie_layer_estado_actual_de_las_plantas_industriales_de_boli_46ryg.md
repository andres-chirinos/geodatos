---
type: "Dataset"
title: "Estado Actual de las Plantas Industriales de Bolivia"
description: "El mapa muestra la clasificación de las plantas industriales nacionales categorizadas por su estado actual, según la matriz de seguimiento."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estado_actual_de_las_plantas_indus_e6875904b56b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estado_actual_de_las_plantas_indus_e6875904b56b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estado_actual_de_las_plantas_industriales_de_boli_46ryg/metadata.json"
    title: "Metadatos de infospie:layer_estado_actual_de_las_plantas_industriales_de_boli_46ryg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estado_actual_de_las_plantas_industriales_de_boli_46ryg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estado Actual de las Plantas Industriales de Bolivia"
    alt_label:
      - "infospie:layer_estado_actual_de_las_plantas_industriales_de_boli_46ryg"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_estado_actual_de_las_plantas_indus_e6875904b56b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estado_actual_de_las_plantas_indus_e6875904b56b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 33058
      sha256: "69b6ad5ba19808cedb0aa1cc9160b85bf32572e8341d759074ab7efb76c3527f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estado_actual_de_las_plantas_indus_e6875904b56b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 149708
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estado_actual_de_las_plantas_indus_e6875904b56b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40106
      sha256: "e15c4dbeffecd8d6af5508b03961865be0022ed076a9cd5f2c5c1c320c8421df"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estado_actual_de_las_plantas_industriales_de_boli_46ryg/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estado_actual_de_las_plantas_industriales_de_boli_46ryg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estado_actual_de_las_plantas_industriales_de_boli_46ryg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.250556, -22.726516, -57.7155, -10.666]
---

# Estado Actual de las Plantas Industriales de Bolivia

El mapa muestra la clasificación de las plantas industriales nacionales categorizadas por su estado actual, según la matriz de seguimiento.

## Ficha técnica

- **Capa original:** `infospie:layer_estado_actual_de_las_plantas_industriales_de_boli_46ryg`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_estado_actual_de_las_plantas_indus_e6875904b56b`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estado_actual_de_las_plantas_indus_e6875904b56b)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 170
- **Extensión WGS84:** `[-69.250556, -22.726516, -57.7155, -10.666]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estado_actual_de_las_plantas_industriales_de_boli_46ryg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estado_actual_de_las_plantas_indus_e6875904b56b) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estado_actual_de_las_plantas_indus_e6875904b56b`).
[^metadata]: Metadatos de infospie:layer_estado_actual_de_las_plantas_industriales_de_boli_46ryg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estado_actual_de_las_plantas_industriales_de_boli_46ryg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estado_actual_de_las_plantas_industriales_de_boli_46ryg/datapackage.json`).
