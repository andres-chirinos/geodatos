---
type: "Dataset"
title: "salubridad"
description: "Capa vectorial cobija:salubridad de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_salubridad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_salubridad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_salubridad/metadata.json"
    title: "Metadatos de cobija:salubridad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_salubridad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "salubridad"
    alt_label:
      - "cobija:salubridad"
      - "geodatosbolivia_cobija_siscat_cobija_salubridad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_salubridad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3244
      sha256: "2b9ace8358678d38d7953b700edfacf06b3c3937598f823dd935d55afc4e78c9"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_salubridad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8476
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_salubridad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18099
      sha256: "204aed0fc8679d00f243bd8df1c031e1c123e9bb34df0d415eb2be0d1dbdde95"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_salubridad/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_salubridad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_salubridad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.783445, -11.120345, -68.751301, -11.009359]
---

# salubridad

Capa vectorial cobija:salubridad de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobija:salubridad`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_cobija_salubridad`](https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_salubridad)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-68.783445, -11.120345, -68.751301, -11.009359]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_salubridad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_salubridad) (`https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_salubridad`).
[^metadata]: Metadatos de cobija:salubridad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_salubridad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_salubridad/datapackage.json`).
