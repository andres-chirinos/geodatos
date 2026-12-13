---
type: "Dataset"
title: "Mapa de Jurisdicción Municipio El Alto 2015"
description: "El Municipio de El Alto, se encuentra ubicado en el departamento de La Paz, en fecha 6 de marzo de 1985, se promulga la Ley 728 de creación de la Cuarta Sección Municipal de la Provincia Murillo con su capital \"El Alto de La Paz\", posteriormente por Ley Nº 2337 del 12 de marzo de 2002, se aprueba l…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_jurisdiccion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_jurisdiccion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_jurisdiccion/metadata.json"
    title: "Metadatos de geonode:elalto_jurisdiccion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_jurisdiccion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Jurisdicción Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_jurisdiccion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_jurisdiccion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_jurisdiccion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8177
      sha256: "c30e4fc06d931a3b240ab21fa06771ef0d9da8c7c36d32700b32b1e9ad512374"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_jurisdiccion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10903
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_jurisdiccion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22270
      sha256: "d2bfd454e77583dea806fe08c9b475256b233f7f67f83bf28f662c1e6cfe00d0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_jurisdiccion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_jurisdiccion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_jurisdiccion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.32013, -16.666984, -68.108265, -16.262662]
---

# Mapa de Jurisdicción Municipio El Alto 2015

El Municipio de El Alto, se encuentra ubicado en el departamento de La Paz, en fecha 6 de marzo de 1985, se promulga la Ley 728 de creación de la Cuarta Sección Municipal de la Provincia Murillo con su capital "El Alto de La Paz", posteriormente por Ley Nº 2337 del 12 de marzo de 2002, se aprueba la delimitación de la Cuarta Sección de la Provincia Murillo con su capital "El Alto". La extensión total del Municipio es de 384.7 Km2 (DOTPE-GAMEA en base a datos DATC-2012). Información proporcionada por el Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_jurisdiccion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_jurisdiccion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_jurisdiccion)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.32013, -16.666984, -68.108265, -16.262662]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_jurisdiccion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_jurisdiccion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_jurisdiccion`).
[^metadata]: Metadatos de geonode:elalto_jurisdiccion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_jurisdiccion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_jurisdiccion/datapackage.json`).
