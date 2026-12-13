---
type: "Dataset"
title: "national_park"
description: "Capa vectorial mapbiomas-venezuela:national_park de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_national_park"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_national_park)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_national_park/metadata.json"
    title: "Metadatos de mapbiomas-venezuela:national_park en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_national_park/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "national_park"
    alt_label:
      - "mapbiomas-venezuela:national_park"
      - "geodatosbolivia_mapbiomas_mapbiomas_venezuela_national_park"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_national_park/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1221052
      sha256: "42cf3a10952138f9b80e850d4975179c7a6340c5bed46afa6592de7826c6f922"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_national_park/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5265369
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_national_park/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 301215
      sha256: "755c211251c69545faa3f6e6973826b1338902dc9a5a4b3532dacda7bc591dce"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_national_park/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_national_park/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_national_park/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.3665, 0.6454, -60.6737, 12.0667]
---

# national_park

Capa vectorial mapbiomas-venezuela:national_park de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-venezuela:national_park`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_venezuela_national_park`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_national_park)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44
- **Extensión WGS84:** `[-73.3665, 0.6454, -60.6737, 12.0667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_national_park/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_national_park) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_national_park`).
[^metadata]: Metadatos de mapbiomas-venezuela:national_park en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_national_park/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_national_park/datapackage.json`).
