---
type: "Dataset"
title: "Amenaza por inundación fluvial"
description: "Mapa de amenaza por inundación fluvial del área urbana del municipio de La Paz, RE 0249/2026, SMRGV-DARPE"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_amenza_inundacion_fluvial"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_amenza_inundacion_fluvial)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_amenza_inundacion_fluvial/metadata.json"
    title: "Metadatos de sit:amenza_inundacion_fluvial en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_amenza_inundacion_fluvial/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza por inundación fluvial"
    alt_label:
      - "sit:amenza_inundacion_fluvial"
      - "geodatosbolivia_lapaz_sit_alt_sit_amenza_inundacion_fluvial"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_amenza_inundacion_fluvial/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10403812
      sha256: "60c0e2d4a4f7241bcdd484d9bcdf04c658d55b57c53d0f8bf6ebf62b2c33a60b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_amenza_inundacion_fluvial/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29935058
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_amenza_inundacion_fluvial/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 518492
      sha256: "79a66463f23396cc2dba0904be2b201feedd0ddfbec98efcd0b4895c68a5201b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_amenza_inundacion_fluvial/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_amenza_inundacion_fluvial/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_amenza_inundacion_fluvial/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.117633, -16.56323, -68.033964, -16.473952]
---

# Amenaza por inundación fluvial

Mapa de amenaza por inundación fluvial del área urbana del municipio de La Paz, RE 0249/2026, SMRGV-DARPE

## Ficha técnica

- **Capa original:** `sit:amenza_inundacion_fluvial`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_amenza_inundacion_fluvial`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_amenza_inundacion_fluvial)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 718
- **Extensión WGS84:** `[-68.117633, -16.56323, -68.033964, -16.473952]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_amenza_inundacion_fluvial/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_amenza_inundacion_fluvial) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_amenza_inundacion_fluvial`).
[^metadata]: Metadatos de sit:amenza_inundacion_fluvial en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_amenza_inundacion_fluvial/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_amenza_inundacion_fluvial/datapackage.json`).
