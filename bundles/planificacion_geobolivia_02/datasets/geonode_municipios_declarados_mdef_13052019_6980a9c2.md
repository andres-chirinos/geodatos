---
type: "Dataset"
title: "Municipios declarados MDEF 13/05/2019"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_13052019_6980a9c2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_13052019_6980a9c2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_13052019_6980a9c2/metadata.json"
    title: "Metadatos de geonode:municipios_declarados_mdef_13052019_6980a9c2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_13052019_6980a9c2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios declarados MDEF 13/05/2019"
    alt_label:
      - "geonode:municipios_declarados_mdef_13052019_6980a9c2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_13052019_6980a9c2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_13052019_6980a9c2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3262236
      sha256: "4e0f779c75d2907334edd553f315bdf54d8e50a69a967d8bde5be12984e7313a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_13052019_6980a9c2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8659363
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_13052019_6980a9c2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 511327
      sha256: "52c6acf46fc40d44c154822b7df889244b7e940f8e2024aac7a4cd0d738ac7fc"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_13052019_6980a9c2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_13052019_6980a9c2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_13052019_6980a9c2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -22.882762, -58.870367, -10.313477]
---

# Municipios declarados MDEF 13/05/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipios_declarados_mdef_13052019_6980a9c2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_13052019_6980a9c2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_13052019_6980a9c2)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 122
- **Extensión WGS84:** `[-69.468839, -22.882762, -58.870367, -10.313477]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_13052019_6980a9c2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_13052019_6980a9c2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_13052019_6980a9c2`).
[^metadata]: Metadatos de geonode:municipios_declarados_mdef_13052019_6980a9c2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_13052019_6980a9c2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_13052019_6980a9c2/datapackage.json`).
