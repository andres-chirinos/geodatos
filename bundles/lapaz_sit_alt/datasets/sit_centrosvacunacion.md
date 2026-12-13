---
type: "Dataset"
title: "Centros de Vacunacion"
description: "Capa vectorial sit:CentrosVacunacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_centrosvacunacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_centrosvacunacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosvacunacion/metadata.json"
    title: "Metadatos de sit:CentrosVacunacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosvacunacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros de Vacunacion"
    alt_label:
      - "sit:CentrosVacunacion"
      - "geodatosbolivia_lapaz_sit_alt_sit_centrosvacunacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_centrosvacunacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3887
      sha256: "8f9bfdd5b362971398605705c08a64751dba0da704880d3cd64a7b9f755aeaf4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_centrosvacunacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6708
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_centrosvacunacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22121
      sha256: "afc5370572151f9f835ad7b3ca94f7373878eb94d3c2af9300ad1aae9fed6054"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosvacunacion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosvacunacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosvacunacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.293888, -16.654827, -68.063128, -16.484212]
---

# Centros de Vacunacion

Capa vectorial sit:CentrosVacunacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:CentrosVacunacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_centrosvacunacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_centrosvacunacion)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-68.293888, -16.654827, -68.063128, -16.484212]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosvacunacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_centrosvacunacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_centrosvacunacion`).
[^metadata]: Metadatos de sit:CentrosVacunacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosvacunacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosvacunacion/datapackage.json`).
