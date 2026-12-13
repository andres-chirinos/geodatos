---
type: "Dataset"
title: "levpuntocontrol"
description: "Capa vectorial levantamiento:levpuntocontrolCatastro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrolcatastro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrolcatastro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrolcatastro/metadata.json"
    title: "Metadatos de levantamiento:levpuntocontrolCatastro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrolcatastro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "levpuntocontrol"
    alt_label:
      - "levantamiento:levpuntocontrolCatastro"
      - "geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrolcatastro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrolcatastro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 245198
      sha256: "8d2feb8cb19c307e41315bdae7923acd7b615f07213847fb196c64b66aa49b1b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrolcatastro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1786284
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrolcatastro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 158321
      sha256: "f569b6b1af95f72305796c4e76fb3ada094fd962d9fbf7cb1b088c47997772f4"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrolcatastro/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrolcatastro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrolcatastro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170635, -16.597186, -68.019845, -16.437789]
---

# levpuntocontrol

Capa vectorial levantamiento:levpuntocontrolCatastro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `levantamiento:levpuntocontrolCatastro`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrolcatastro`](https://archive.org/details/geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrolcatastro)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170635, -16.597186, -68.019845, -16.437789]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrolcatastro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrolcatastro) (`https://archive.org/details/geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrolcatastro`).
[^metadata]: Metadatos de levantamiento:levpuntocontrolCatastro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrolcatastro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrolcatastro/datapackage.json`).
