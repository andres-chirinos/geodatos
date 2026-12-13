---
type: "Dataset"
title: "Sitiosde Interes Turisticos"
description: "Sitio de Interes turisticos relevados por la Unidad de Gestion Turistica (2015)"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_sitiosturisticos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_sitiosturisticos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sitiosturisticos/metadata.json"
    title: "Metadatos de sit:sitiosturisticos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sitiosturisticos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sitiosde Interes Turisticos"
    alt_label:
      - "sit:sitiosturisticos"
      - "geodatosbolivia_lapaz_sit_alt_sit_sitiosturisticos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_sitiosturisticos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15343
      sha256: "8c529da987f31c23cd8c290cf7ad65907bd7a60ac07603c69a152a87ee0c8b84"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_sitiosturisticos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 73651
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_sitiosturisticos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26031
      sha256: "5ce3e8f6347c9573323c026b6d921eae46bbb8337c28f047e5ad4ad371a1a03a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sitiosturisticos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sitiosturisticos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sitiosturisticos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169178, -16.574333, -67.706684, -15.666792]
---

# Sitiosde Interes Turisticos

Sitio de Interes turisticos relevados por la Unidad de Gestion Turistica (2015)

## Ficha técnica

- **Capa original:** `sit:sitiosturisticos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_sitiosturisticos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_sitiosturisticos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 160
- **Extensión WGS84:** `[-68.169178, -16.574333, -67.706684, -15.666792]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sitiosturisticos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_sitiosturisticos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_sitiosturisticos`).
[^metadata]: Metadatos de sit:sitiosturisticos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sitiosturisticos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sitiosturisticos/datapackage.json`).
