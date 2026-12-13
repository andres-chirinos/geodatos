---
type: "Dataset"
title: "Piscinas de Evaporación"
description: "El mapa muestra la extensión de las piscinas de evaporación de la línea 1 a la 12, amplias áreas en los salares donde la salmuera se concentra mediante la evaporación natural para la extracción del litio."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_piscinas_de_evaporacion_xyz7wl"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_piscinas_de_evaporacion_xyz7wl)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_piscinas_de_evaporacion_xyz7wl/metadata.json"
    title: "Metadatos de infospie:layer_piscinas_de_evaporacion_xyz7wl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_piscinas_de_evaporacion_xyz7wl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Piscinas de Evaporación"
    alt_label:
      - "infospie:layer_piscinas_de_evaporacion_xyz7wl"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_piscinas_de_evaporacion_xyz7wl"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_piscinas_de_evaporacion_xyz7wl/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2539
      sha256: "8903d1cf0c20ffd3c87dcb0678fdfb48bf6c862e628dba4352ac8cabd967251b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_piscinas_de_evaporacion_xyz7wl/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 614
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_piscinas_de_evaporacion_xyz7wl/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17258
      sha256: "0ff4be2f7901c0fa1213b1754b3a8a929d38c06ec6693e13c7cc2792d7196ac0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_piscinas_de_evaporacion_xyz7wl/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_piscinas_de_evaporacion_xyz7wl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_piscinas_de_evaporacion_xyz7wl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.392371, -20.56625, -67.353599, -20.534168]
---

# Piscinas de Evaporación

El mapa muestra la extensión de las piscinas de evaporación de la línea 1 a la 12, amplias áreas en los salares donde la salmuera se concentra mediante la evaporación natural para la extracción del litio.

## Ficha técnica

- **Capa original:** `infospie:layer_piscinas_de_evaporacion_xyz7wl`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_piscinas_de_evaporacion_xyz7wl`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_piscinas_de_evaporacion_xyz7wl)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.392371, -20.56625, -67.353599, -20.534168]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_piscinas_de_evaporacion_xyz7wl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_piscinas_de_evaporacion_xyz7wl) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_piscinas_de_evaporacion_xyz7wl`).
[^metadata]: Metadatos de infospie:layer_piscinas_de_evaporacion_xyz7wl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_piscinas_de_evaporacion_xyz7wl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_piscinas_de_evaporacion_xyz7wl/datapackage.json`).
