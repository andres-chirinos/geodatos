---
type: "Dataset"
title: "Mercados Moviles"
description: "Mercados Moviles del productor al consumidor."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mercadosmoviles"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mercadosmoviles)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mercadosmoviles/metadata.json"
    title: "Metadatos de sit:mercadosmoviles en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mercadosmoviles/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mercados Moviles"
    alt_label:
      - "sit:mercadosmoviles"
      - "geodatosbolivia_lapaz_sit_sit_mercadosmoviles"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mercadosmoviles/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9950
      sha256: "b431234443af0f6f61e5658fb6d8eaf82449ba01a862dc29acf563f3a2f5ff8d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mercadosmoviles/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32329
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mercadosmoviles/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23767
      sha256: "9f516df2fbd879458cdf4ed81db10f759d6b72a26cb9f59f62d31ca4a11415fb"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mercadosmoviles/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mercadosmoviles/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mercadosmoviles/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.168293, -16.591346, -68.036919, -16.446719]
---

# Mercados Moviles

Mercados Moviles del productor al consumidor.

## Ficha técnica

- **Capa original:** `sit:mercadosmoviles`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_mercadosmoviles`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mercadosmoviles)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 68
- **Extensión WGS84:** `[-68.168293, -16.591346, -68.036919, -16.446719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mercadosmoviles/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mercadosmoviles) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mercadosmoviles`).
[^metadata]: Metadatos de sit:mercadosmoviles en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mercadosmoviles/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mercadosmoviles/datapackage.json`).
