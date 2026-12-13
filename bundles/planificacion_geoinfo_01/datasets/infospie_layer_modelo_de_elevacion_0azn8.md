---
type: "Dataset"
title: "Modelo de elevación"
description: "El mapa presenta las variaciones de elevación del terreno."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_0azn8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_0azn8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_0azn8/metadata.json"
    title: "Metadatos de infospie:layer_modelo_de_elevacion_0azn8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_0azn8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Modelo de elevación"
    alt_label:
      - "infospie:layer_modelo_de_elevacion_0azn8"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_0azn8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_0azn8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19101449
      sha256: "196985d499c6f4720c62b1c8a911e51ea5478aed48988b7d462d3b57bd8a18f7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_0azn8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 67907882
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_0azn8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7809571
      sha256: "be480f934b2ad16842e005c7c2199f571302dfa1934457b29974c993c2c58ecc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_0azn8/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_0azn8/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_0azn8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644574, -22.905507, -57.454508, -9.670546]
---

# Modelo de elevación

El mapa presenta las variaciones de elevación del terreno.

## Ficha técnica

- **Capa original:** `infospie:layer_modelo_de_elevacion_0azn8`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_0azn8`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_0azn8)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1230
- **Extensión WGS84:** `[-69.644574, -22.905507, -57.454508, -9.670546]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_0azn8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_0azn8) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_0azn8`).
[^metadata]: Metadatos de infospie:layer_modelo_de_elevacion_0azn8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_0azn8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_0azn8/datapackage.json`).
