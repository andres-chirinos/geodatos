---
type: "Dataset"
title: "indigenous_territory"
description: "Capa vectorial mapbiomas-brasil:indigenous_territory de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_indigenous_territory"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_indigenous_territory)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_indigenous_territory/metadata.json"
    title: "Metadatos de mapbiomas-brasil:indigenous_territory en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_indigenous_territory/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "indigenous_territory"
    alt_label:
      - "mapbiomas-brasil:indigenous_territory"
      - "geodatosbolivia_mapbiomas_mapbiomas_brasil_indigenous_territory"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_indigenous_territory/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6099827
      sha256: "2a53e883dc6c707cbee4e4e68d3c15715cbe0346b48811476835002569f9f67d"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_indigenous_territory/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33153090
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_indigenous_territory/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 986081
      sha256: "4e06a0fb6477fe8aa93c147d665b037553366d12f19f5d90c6d61bd0d605651f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_indigenous_territory/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_indigenous_territory/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_indigenous_territory/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.7252, -31.2052, -34.929, 5.2721]
---

# indigenous_territory

Capa vectorial mapbiomas-brasil:indigenous_territory de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-brasil:indigenous_territory`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_brasil_indigenous_territory`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_indigenous_territory)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 627
- **Extensión WGS84:** `[-73.7252, -31.2052, -34.929, 5.2721]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_indigenous_territory/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_indigenous_territory) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_indigenous_territory`).
[^metadata]: Metadatos de mapbiomas-brasil:indigenous_territory en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_indigenous_territory/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_indigenous_territory/datapackage.json`).
