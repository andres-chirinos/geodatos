---
type: "Dataset"
title: "ArchivoManzana3D"
description: "Capa vectorial catastro:ArchivoManzana3D de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_archivomanzana3d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_archivomanzana3d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivomanzana3d/metadata.json"
    title: "Metadatos de catastro:ArchivoManzana3D en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivomanzana3d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ArchivoManzana3D"
    alt_label:
      - "catastro:ArchivoManzana3D"
      - "geodatosbolivia_lapaz_sit_alt_catastro_archivomanzana3d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_archivomanzana3d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 301839
      sha256: "3e8f894b5da34970a42bebb32444c6a3f44f923aaee921b0501e387ec41e7b23"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_archivomanzana3d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 912398
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_archivomanzana3d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61333
      sha256: "a9eff56d67635c8497bac5aaf98df93ab44d252029a0b34047e89bce3510ed65"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivomanzana3d/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivomanzana3d/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivomanzana3d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.144444, -16.516351, -68.115061, -16.482948]
---

# ArchivoManzana3D

Capa vectorial catastro:ArchivoManzana3D de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:ArchivoManzana3D`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_archivomanzana3d`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_archivomanzana3d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 325
- **Extensión WGS84:** `[-68.144444, -16.516351, -68.115061, -16.482948]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivomanzana3d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_archivomanzana3d) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_archivomanzana3d`).
[^metadata]: Metadatos de catastro:ArchivoManzana3D en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivomanzana3d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivomanzana3d/datapackage.json`).
