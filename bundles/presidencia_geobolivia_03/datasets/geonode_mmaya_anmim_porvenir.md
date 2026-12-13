---
type: "Dataset"
title: "Área Natural de Manejo Integrado del Bosque de Porvenir - GAM Porvenir"
description: "Información geográfica del Área Natural de Manejo Integrado Municipal del Bosque de Porvenir, creada mediante la Ley Autonómica Municipal No. 08/2020 de fecha 26 de agosto de 2020, ubicada en la jurisdicción del municipio de Porvenir del departamento de Pando. Constituye un área protegida municipal…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmim_porvenir"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmim_porvenir)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmim_porvenir/metadata.json"
    title: "Metadatos de geonode:mmaya_anmim_porvenir en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmim_porvenir/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado del Bosque de Porvenir - GAM Porvenir"
    alt_label:
      - "geonode:mmaya_anmim_porvenir"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmim_porvenir"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmim_porvenir/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20469
      sha256: "3b6171946c6e2474abfb7f58801386c6c3067c9bf71b2cad21504c12702bd21f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmim_porvenir/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33735
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmim_porvenir/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26348
      sha256: "ef2b99cce3d7edb76ca345a4a4667984001d0af04ba674d6d64ba54457d0e1e9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmim_porvenir/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmim_porvenir/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmim_porvenir/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.769923, -11.275328, -68.382315, -11.058056]
---

# Área Natural de Manejo Integrado del Bosque de Porvenir - GAM Porvenir

Información geográfica del Área Natural de Manejo Integrado Municipal del Bosque de Porvenir, creada mediante la Ley Autonómica Municipal No. 08/2020 de fecha 26 de agosto de 2020, ubicada en la jurisdicción del municipio de Porvenir del departamento de Pando. Constituye un área protegida municipal bajo la categoría de manejo de Área Natural de Manejo Integrado y forma parte del Sistema Nacional de Área Protegida de Bolivia.

## Ficha técnica

- **Capa original:** `geonode:mmaya_anmim_porvenir`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmim_porvenir`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmim_porvenir)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.769923, -11.275328, -68.382315, -11.058056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmim_porvenir/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmim_porvenir) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmim_porvenir`).
[^metadata]: Metadatos de geonode:mmaya_anmim_porvenir en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmim_porvenir/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmim_porvenir/datapackage.json`).
