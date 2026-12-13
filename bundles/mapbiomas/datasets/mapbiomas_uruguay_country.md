---
type: "Dataset"
title: "country"
description: "Capa vectorial mapbiomas-uruguay:country de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_country"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_uruguay_country)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_country/metadata.json"
    title: "Metadatos de mapbiomas-uruguay:country en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_country/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "country"
    alt_label:
      - "mapbiomas-uruguay:country"
      - "geodatosbolivia_mapbiomas_mapbiomas_uruguay_country"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_country/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 213613
      sha256: "a84c3076864e0c62680745da87cc1dedb85d0611157c791103ccf119e60544ed"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_country/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 788992
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_country/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 73262
      sha256: "3ab4481d49028ab9dc4dc4654aebf38131cfa465cf9dff8d4447e7925448fd5a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_country/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_country/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_country/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-58.4388, -34.9739, -53.1811, -30.0856]
---

# country

Capa vectorial mapbiomas-uruguay:country de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-uruguay:country`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_uruguay_country`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_country)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-58.4388, -34.9739, -53.1811, -30.0856]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_country/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_uruguay_country) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_country`).
[^metadata]: Metadatos de mapbiomas-uruguay:country en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_country/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_country/datapackage.json`).
