---
type: "Dataset"
title: "municipality_protected_area_integral_protection"
description: "Capa vectorial mapbiomas-brasil:municipality_protected_area_integral_protection de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality_protected_area_integral_protection"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality_protected_area_integral_protection)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality_protected_area_integral_protection/metadata.json"
    title: "Metadatos de mapbiomas-brasil:municipality_protected_area_integral_protection en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality_protected_area_integral_protection/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "municipality_protected_area_integral_protection"
    alt_label:
      - "mapbiomas-brasil:municipality_protected_area_integral_protection"
      - "geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality_protected_area_integral_protection"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality_protected_area_integral_protection/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 385796
      sha256: "79323d656d83d2308e876edb533ce2e95a7ef0a301ea147f6ec389cc5498c2e4"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality_protected_area_integral_protection/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2297887
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality_protected_area_integral_protection/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56872
      sha256: "af2bc0ae442b09dfa38622398cb825bcca3beef520b1fbdaea50548689581518"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality_protected_area_integral_protection/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality_protected_area_integral_protection/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality_protected_area_integral_protection/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.2262, -32.188, -34.8536, 0.9255]
---

# municipality_protected_area_integral_protection

Capa vectorial mapbiomas-brasil:municipality_protected_area_integral_protection de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-brasil:municipality_protected_area_integral_protection`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality_protected_area_integral_protection`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality_protected_area_integral_protection)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 274
- **Extensión WGS84:** `[-62.2262, -32.188, -34.8536, 0.9255]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality_protected_area_integral_protection/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality_protected_area_integral_protection) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality_protected_area_integral_protection`).
[^metadata]: Metadatos de mapbiomas-brasil:municipality_protected_area_integral_protection en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality_protected_area_integral_protection/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality_protected_area_integral_protection/datapackage.json`).
