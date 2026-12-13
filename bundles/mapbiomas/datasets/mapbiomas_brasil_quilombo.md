---
type: "Dataset"
title: "quilombo"
description: "Capa vectorial mapbiomas-brasil:quilombo de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_quilombo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_quilombo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_quilombo/metadata.json"
    title: "Metadatos de mapbiomas-brasil:quilombo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_quilombo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "quilombo"
    alt_label:
      - "mapbiomas-brasil:quilombo"
      - "geodatosbolivia_mapbiomas_mapbiomas_brasil_quilombo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_quilombo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 601509
      sha256: "e621755292d7eab145eaacd6e0bea2bde10bd706b987462cec03121a31de6b78"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_quilombo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3042965
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_quilombo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 95618
      sha256: "036fd950534e2f37b6a829f3fb0767576a72134cf5ce65f767fb98997ac2f96e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_quilombo/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_quilombo/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_quilombo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.1918, -31.6003, -34.8094, 2.9551]
---

# quilombo

Capa vectorial mapbiomas-brasil:quilombo de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-brasil:quilombo`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_brasil_quilombo`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_quilombo)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 415
- **Extensión WGS84:** `[-64.1918, -31.6003, -34.8094, 2.9551]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_quilombo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_quilombo) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_quilombo`).
[^metadata]: Metadatos de mapbiomas-brasil:quilombo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_quilombo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_quilombo/datapackage.json`).
