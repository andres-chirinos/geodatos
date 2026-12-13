---
type: "Dataset"
title: "federal_protected_area_integral_protection"
description: "Capa vectorial mapbiomas-brasil:federal_protected_area_integral_protection de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_federal_protected_area_integral_protection"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_federal_protected_area_integral_protection)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_federal_protected_area_integral_protection/metadata.json"
    title: "Metadatos de mapbiomas-brasil:federal_protected_area_integral_protection en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_federal_protected_area_integral_protection/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "federal_protected_area_integral_protection"
    alt_label:
      - "mapbiomas-brasil:federal_protected_area_integral_protection"
      - "geodatosbolivia_mapbiomas_mapbiomas_brasil_federal_protected_area_integral_protection"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_federal_protected_area_integral_protection/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2267751
      sha256: "dba5da0085d1b391c9ad215daba2178afa177d8ac6f9413be1d18a75c862c3de"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_federal_protected_area_integral_protection/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10511532
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_federal_protected_area_integral_protection/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 273663
      sha256: "db62f80c67f0b62f3fd02654d78159c535b5134c662ab9b34b7eea064b05d895"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_federal_protected_area_integral_protection/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_federal_protected_area_integral_protection/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_federal_protected_area_integral_protection/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.9907, -32.9234, -27.2497, 5.2723]
---

# federal_protected_area_integral_protection

Capa vectorial mapbiomas-brasil:federal_protected_area_integral_protection de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-brasil:federal_protected_area_integral_protection`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_brasil_federal_protected_area_integral_protection`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_federal_protected_area_integral_protection)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 149
- **Extensión WGS84:** `[-73.9907, -32.9234, -27.2497, 5.2723]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_federal_protected_area_integral_protection/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_federal_protected_area_integral_protection) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_federal_protected_area_integral_protection`).
[^metadata]: Metadatos de mapbiomas-brasil:federal_protected_area_integral_protection en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_federal_protected_area_integral_protection/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_federal_protected_area_integral_protection/datapackage.json`).
