---
type: "Dataset"
title: "Área Natural de Gestión Integral de la Cuenca del Arroyo Bahía - GAM Cobija"
description: "Información geográfica del Área Natural de Gestión Integral de la Cuenca del Arroyo Bahía, creada mediante la Ley Autonómica Municipal No. 08/2022 de fecha 5 de abril de 2022, ubicada en la jurisdicción del municipio de Cobija del departamento de Pando."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_angicab"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_angicab)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_angicab/metadata.json"
    title: "Metadatos de geonode:mmaya_angicab en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_angicab/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Gestión Integral de la Cuenca del Arroyo Bahía - GAM Cobija"
    alt_label:
      - "geonode:mmaya_angicab"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_angicab"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_angicab/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12188
      sha256: "38863ed90ba6f8109485f14819da9ff5a4d3f46dded5ae8200100698b7e074b6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_angicab/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31071
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_angicab/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22876
      sha256: "6902415f40c16759cf71bcc09ff98f1f6622b985a68707ff11b5018a477ef90a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_angicab/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_angicab/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_angicab/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.784071, -11.148187, -68.710918, -11.035759]
---

# Área Natural de Gestión Integral de la Cuenca del Arroyo Bahía - GAM Cobija

Información geográfica del Área Natural de Gestión Integral de la Cuenca del Arroyo Bahía, creada mediante la Ley Autonómica Municipal No. 08/2022 de fecha 5 de abril de 2022, ubicada en la jurisdicción del municipio de Cobija del departamento de Pando.

## Ficha técnica

- **Capa original:** `geonode:mmaya_angicab`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_angicab`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_angicab)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.784071, -11.148187, -68.710918, -11.035759]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_angicab/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_angicab) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_angicab`).
[^metadata]: Metadatos de geonode:mmaya_angicab en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_angicab/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_angicab/datapackage.json`).
