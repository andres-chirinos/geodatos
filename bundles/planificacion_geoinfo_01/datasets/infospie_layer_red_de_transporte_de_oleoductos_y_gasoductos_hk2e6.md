---
type: "Dataset"
title: "Red de Transporte de Oleoductos y Gasoductos"
description: "El mapa presenta la red nacional de oleoductos y gasoductos, resaltando su distribución geográfica y las principales rutas que articulan el transporte de hidrocarburos entre las distintas regiones del país."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_transporte_de_oleoductos_y_f0128292948a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_transporte_de_oleoductos_y_f0128292948a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_transporte_de_oleoductos_y_gasoductos_hk2e6/metadata.json"
    title: "Metadatos de infospie:layer_red_de_transporte_de_oleoductos_y_gasoductos_hk2e6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_transporte_de_oleoductos_y_gasoductos_hk2e6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Transporte de Oleoductos y Gasoductos"
    alt_label:
      - "infospie:layer_red_de_transporte_de_oleoductos_y_gasoductos_hk2e6"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_transporte_de_oleoductos_y_f0128292948a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_transporte_de_oleoductos_y_f0128292948a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5083172
      sha256: "b514e84c8968a545a9f88db5dbabf2ab6452f66cbc672a9fb2f427d97f8b5e03"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_transporte_de_oleoductos_y_f0128292948a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12482628
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_transporte_de_oleoductos_y_f0128292948a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 319709
      sha256: "140320fa325452ce1a87e2c2a099aa8e66b2327cae781ca7b101c4fd9b31fd96"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_transporte_de_oleoductos_y_gasoductos_hk2e6/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_transporte_de_oleoductos_y_gasoductos_hk2e6/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_transporte_de_oleoductos_y_gasoductos_hk2e6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.454214, -22.041371, -57.81941, -16.576065]
---

# Red de Transporte de Oleoductos y Gasoductos

El mapa presenta la red nacional de oleoductos y gasoductos, resaltando su distribución geográfica y las principales rutas que articulan el transporte de hidrocarburos entre las distintas regiones del país.

## Ficha técnica

- **Capa original:** `infospie:layer_red_de_transporte_de_oleoductos_y_gasoductos_hk2e6`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_transporte_de_oleoductos_y_f0128292948a`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_transporte_de_oleoductos_y_f0128292948a)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 463
- **Extensión WGS84:** `[-69.454214, -22.041371, -57.81941, -16.576065]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_transporte_de_oleoductos_y_gasoductos_hk2e6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_transporte_de_oleoductos_y_f0128292948a) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_transporte_de_oleoductos_y_f0128292948a`).
[^metadata]: Metadatos de infospie:layer_red_de_transporte_de_oleoductos_y_gasoductos_hk2e6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_transporte_de_oleoductos_y_gasoductos_hk2e6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_transporte_de_oleoductos_y_gasoductos_hk2e6/datapackage.json`).
