---
type: "Dataset"
title: "biogeographic_regions"
description: "Capa vectorial mapbiomas-colombia:biogeographic_regions de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_biogeographic_regions"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_biogeographic_regions)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biogeographic_regions/metadata.json"
    title: "Metadatos de mapbiomas-colombia:biogeographic_regions en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biogeographic_regions/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "biogeographic_regions"
    alt_label:
      - "mapbiomas-colombia:biogeographic_regions"
      - "geodatosbolivia_mapbiomas_mapbiomas_colombia_biogeographic_regions"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_biogeographic_regions/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2135581
      sha256: "8db1cc2cbe30ededa9fddbf933098c50476826d6e559aec38239e0fe816a4bde"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_biogeographic_regions/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9920086
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_biogeographic_regions/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 295121
      sha256: "43e8b47f271470d9c6db1f723ce54ca36aa8dd65cedb7278df6ba0559b94069e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biogeographic_regions/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biogeographic_regions/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biogeographic_regions/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.7448, -4.2259, -66.8569, 13.4038]
---

# biogeographic_regions

Capa vectorial mapbiomas-colombia:biogeographic_regions de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-colombia:biogeographic_regions`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_colombia_biogeographic_regions`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_biogeographic_regions)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-81.7448, -4.2259, -66.8569, 13.4038]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biogeographic_regions/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_biogeographic_regions) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_biogeographic_regions`).
[^metadata]: Metadatos de mapbiomas-colombia:biogeographic_regions en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biogeographic_regions/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biogeographic_regions/datapackage.json`).
