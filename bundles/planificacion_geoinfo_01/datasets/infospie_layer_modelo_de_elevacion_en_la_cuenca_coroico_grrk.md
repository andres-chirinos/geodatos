---
type: "Dataset"
title: "Modelo de elevación en la cuenca Coroico"
description: "El mapa muestra el Modelo de elevación de la Cuenca Coroico"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk/metadata.json"
    title: "Metadatos de infospie:layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Modelo de elevación en la cuenca Coroico"
    alt_label:
      - "infospie:layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6495190
      sha256: "1246312b409b14a1c469c3df7f159c50d0e5c6dab397d31ec8e6e3832a5b4a5c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23531522
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5538416
      sha256: "e48d3475a7a0e8e07916f5d53b0736de31194a9bdad6e1f6ae900fd53b598fbe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538143, -16.420677, -67.226778, -15.099475]
---

# Modelo de elevación en la cuenca Coroico

El mapa muestra el Modelo de elevación de la Cuenca Coroico

## Ficha técnica

- **Capa original:** `infospie:layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4169
- **Extensión WGS84:** `[-68.538143, -16.420677, -67.226778, -15.099475]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk`).
[^metadata]: Metadatos de infospie:layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_modelo_de_elevacion_en_la_cuenca_coroico_grrk/datapackage.json`).
