---
type: "Dataset"
title: "tblCoordenadaPOAGeom"
description: "Capa vectorial lapaz:tblCoordenadaPOAGeom de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoageom"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoageom)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoageom/metadata.json"
    title: "Metadatos de lapaz:tblCoordenadaPOAGeom en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoageom/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tblCoordenadaPOAGeom"
    alt_label:
      - "lapaz:tblCoordenadaPOAGeom"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoageom"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoageom/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1592360
      sha256: "dfa2ef9327554c17576742c5c19e057689dc962e08b6d9412de21feac51da237"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoageom/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9649152
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoageom/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 484155
      sha256: "6a131374cec4d798c7abb4e180b8112039e96a8d22de80ffcb8958e48c10ed1f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoageom/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoageom/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoageom/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.379058, -16.681205, -67.479242, -15.472987]
---

# tblCoordenadaPOAGeom

Capa vectorial lapaz:tblCoordenadaPOAGeom de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:tblCoordenadaPOAGeom`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoageom`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoageom)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 24441
- **Extensión WGS84:** `[-68.379058, -16.681205, -67.479242, -15.472987]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoageom/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoageom) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoageom`).
[^metadata]: Metadatos de lapaz:tblCoordenadaPOAGeom en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoageom/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoageom/datapackage.json`).
