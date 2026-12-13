---
type: "Dataset"
title: "Incendios Activos en 9 Municipios Críticos Departamento de Santa Cruz el 21 agosto 2019_ Bolivia"
description: "El mapa muestra los 9 municipios críticos por incendios activos registrados el 21 de agosto del 2019 en el departamento de Santa Cruz, por la Autoridad de Fiscalización y Control de Bosques y Tierra (ABT), estos municipios son: Charagua, San Ignacio, San Matías, Puerto Suárez, San Rafael, San José,…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_abt_21082019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipio_abt_21082019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_abt_21082019/metadata.json"
    title: "Metadatos de geonode:municipio_abt_21082019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_abt_21082019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Incendios Activos en 9 Municipios Críticos Departamento de Santa Cruz el 21 agosto 2019_ Bolivia"
    alt_label:
      - "geonode:municipio_abt_21082019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipio_abt_21082019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_abt_21082019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 516260
      sha256: "7477809b5eb24a06080f1e3ad45ba3d0ae5e902debb14945d0b0fca378e5678b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_abt_21082019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1043122
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_abt_21082019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99026
      sha256: "93a016df96f5ccc577b2e47e7c1794b06499858366c059d6ba1472342571052e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_abt_21082019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_abt_21082019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_abt_21082019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.481842, -20.442616, -57.636517, -13.475739]
---

# Incendios Activos en 9 Municipios Críticos Departamento de Santa Cruz el 21 agosto 2019_ Bolivia

El mapa muestra los 9 municipios críticos por incendios activos registrados el 21 de agosto del 2019 en el departamento de Santa Cruz, por la Autoridad de Fiscalización y Control de Bosques y Tierra (ABT), estos municipios son: Charagua, San Ignacio, San Matías, Puerto Suárez, San Rafael, San José, Concepción, El Carmen Rivero Tórrez y Roboré, con un total de 23 incendios. Información obtenida de la ABT a fecha 22 de agosto.

## Ficha técnica

- **Capa original:** `geonode:municipio_abt_21082019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipio_abt_21082019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_abt_21082019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-63.481842, -20.442616, -57.636517, -13.475739]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_abt_21082019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipio_abt_21082019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_abt_21082019`).
[^metadata]: Metadatos de geonode:municipio_abt_21082019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_abt_21082019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_abt_21082019/datapackage.json`).
