---
type: "Dataset"
title: "indigenous_communities"
description: "Capa vectorial mapbiomas-paraguay:indigenous_communities de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_indigenous_communities"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_indigenous_communities)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_indigenous_communities/metadata.json"
    title: "Metadatos de mapbiomas-paraguay:indigenous_communities en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_indigenous_communities/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "indigenous_communities"
    alt_label:
      - "mapbiomas-paraguay:indigenous_communities"
      - "geodatosbolivia_mapbiomas_mapbiomas_paraguay_indigenous_communities"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_indigenous_communities/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 312940
      sha256: "b5b8f4cd25d21d59ed56acf11296bef286de556c3803b429650e743c0a666193"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_indigenous_communities/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1624743
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_indigenous_communities/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 130493
      sha256: "e9e90584ac5cc4f8069bf0cd311a6570ed108a266c176c67c87303b61e62b219"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_indigenous_communities/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_indigenous_communities/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_indigenous_communities/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.5271, -27.2736, -54.3639, -20.2445]
---

# indigenous_communities

Capa vectorial mapbiomas-paraguay:indigenous_communities de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-paraguay:indigenous_communities`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_paraguay_indigenous_communities`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_indigenous_communities)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 829
- **Extensión WGS84:** `[-62.5271, -27.2736, -54.3639, -20.2445]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_indigenous_communities/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_indigenous_communities) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_indigenous_communities`).
[^metadata]: Metadatos de mapbiomas-paraguay:indigenous_communities en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_indigenous_communities/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_indigenous_communities/datapackage.json`).
