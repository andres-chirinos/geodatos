---
type: "Dataset"
title: "zonas_epsa"
description: "Capa vectorial cobija:zonas_epsa de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "cobija_siscat"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_zonas_epsa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_zonas_epsa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_zonas_epsa/metadata.json"
    title: "Metadatos de cobija:zonas_epsa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_zonas_epsa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "zonas_epsa"
    alt_label:
      - "cobija:zonas_epsa"
      - "geodatosbolivia_cobija_siscat_cobija_zonas_epsa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_zonas_epsa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1129790
      sha256: "1f356fa61c6b13608c063405aac86b3b3a03b3f97f3399e20243d7a4dbe8f02e"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_zonas_epsa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3482083
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_zonas_epsa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 144574
      sha256: "1e5602497ee7c7607d3c4e3c18aa619dd8af00d64d2d6e058dcdc6b79d5794b8"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/cobija_siscat.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_zonas_epsa/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_zonas_epsa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_zonas_epsa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.806641, -11.095074, -68.748251, -11.003574]
---

# zonas_epsa

Capa vectorial cobija:zonas_epsa de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobija:zonas_epsa`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_cobija_zonas_epsa`](https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_zonas_epsa)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.806641, -11.095074, -68.748251, -11.003574]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_zonas_epsa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_zonas_epsa) (`https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_zonas_epsa`).
[^metadata]: Metadatos de cobija:zonas_epsa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_zonas_epsa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_zonas_epsa/datapackage.json`).
