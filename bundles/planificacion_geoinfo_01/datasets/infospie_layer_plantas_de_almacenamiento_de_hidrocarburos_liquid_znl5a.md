---
type: "Dataset"
title: "Plantas de Almacenamiento de Hidrocarburos Líquidos"
description: "El mapa muestra la distribución geográfica de las plantas de almacenamiento de hidrocarburos líquidos en el territorio nacional, de acuerdo con la información proporcionada por YPFB. Esta representación permite identificar su ubicación estratégica y su importancia dentro de la red de suministro ene…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_almacenamiento_de_hidro_8492ea21beb8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_almacenamiento_de_hidro_8492ea21beb8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_almacenamiento_de_hidrocarburos_liquid_znl5a/metadata.json"
    title: "Metadatos de infospie:layer_plantas_de_almacenamiento_de_hidrocarburos_liquid_znl5a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_almacenamiento_de_hidrocarburos_liquid_znl5a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantas de Almacenamiento de Hidrocarburos Líquidos"
    alt_label:
      - "infospie:layer_plantas_de_almacenamiento_de_hidrocarburos_liquid_znl5a"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_almacenamiento_de_hidro_8492ea21beb8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_almacenamiento_de_hidro_8492ea21beb8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6071
      sha256: "8cd0dc6a945a667219eeb92bfad044c1f195311742f26bf18c616f0187ccd4ea"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_almacenamiento_de_hidro_8492ea21beb8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10208
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_almacenamiento_de_hidro_8492ea21beb8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23482
      sha256: "e97b1001f464451c7dd4cbc935b749976ea215c8a7400f6c3ead520ecfe1a768"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_almacenamiento_de_hidrocarburos_liquid_znl5a/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_almacenamiento_de_hidrocarburos_liquid_znl5a/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_almacenamiento_de_hidrocarburos_liquid_znl5a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.755613, -22.074625, -57.796722, -10.807364]
---

# Plantas de Almacenamiento de Hidrocarburos Líquidos

El mapa muestra la distribución geográfica de las plantas de almacenamiento de hidrocarburos líquidos en el territorio nacional, de acuerdo con la información proporcionada por YPFB. Esta representación permite identificar su ubicación estratégica y su importancia dentro de la red de suministro energético del país.

## Ficha técnica

- **Capa original:** `infospie:layer_plantas_de_almacenamiento_de_hidrocarburos_liquid_znl5a`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_almacenamiento_de_hidro_8492ea21beb8`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_almacenamiento_de_hidro_8492ea21beb8)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-68.755613, -22.074625, -57.796722, -10.807364]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_almacenamiento_de_hidrocarburos_liquid_znl5a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_almacenamiento_de_hidro_8492ea21beb8) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_almacenamiento_de_hidro_8492ea21beb8`).
[^metadata]: Metadatos de infospie:layer_plantas_de_almacenamiento_de_hidrocarburos_liquid_znl5a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_almacenamiento_de_hidrocarburos_liquid_znl5a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_almacenamiento_de_hidrocarburos_liquid_znl5a/datapackage.json`).
