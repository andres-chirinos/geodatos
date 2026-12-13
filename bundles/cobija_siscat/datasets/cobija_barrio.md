---
type: "Dataset"
title: "barrio"
description: "Capa vectorial cobija:barrio de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_barrio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_barrio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_barrio/metadata.json"
    title: "Metadatos de cobija:barrio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_barrio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "barrio"
    alt_label:
      - "cobija:barrio"
      - "geodatosbolivia_cobija_siscat_cobija_barrio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_barrio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21981
      sha256: "df1bf84195196b85b447d9ca46737443a33eda6c1ba36a9007d02504cc026811"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_barrio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 61862
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_barrio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33771
      sha256: "ff21e7f05202bcf0f43dc7c57eaa7540d020f2ea8d7c45d6bdc0cef262b90b9b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_barrio/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_barrio/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_barrio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.805773, -11.069729, -68.747805, -11.003548]
---

# barrio

Capa vectorial cobija:barrio de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobija:barrio`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_cobija_barrio`](https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_barrio)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 50
- **Extensión WGS84:** `[-68.805773, -11.069729, -68.747805, -11.003548]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_barrio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_barrio) (`https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_barrio`).
[^metadata]: Metadatos de cobija:barrio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_barrio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_barrio/datapackage.json`).
