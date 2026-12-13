---
type: "Dataset"
title: "Municipios declarados MDEF 07/03/2019"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_07032019_a4b7a45d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_07032019_a4b7a45d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_07032019_a4b7a45d/metadata.json"
    title: "Metadatos de geonode:municipios_declarados_mdef_07032019_a4b7a45d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_07032019_a4b7a45d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios declarados MDEF 07/03/2019"
    alt_label:
      - "geonode:municipios_declarados_mdef_07032019_a4b7a45d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_07032019_a4b7a45d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_07032019_a4b7a45d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2176483
      sha256: "da20696c54beaff41e19a9353c05b86103cd99c6cde1d72a00e8586c61f84590"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_07032019_a4b7a45d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5282658
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_07032019_a4b7a45d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 222591
      sha256: "931356deade3c27a6732289d552c18fe83b513126a4661c30c4a1e5b9ae9bd7d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_07032019_a4b7a45d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_07032019_a4b7a45d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_07032019_a4b7a45d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.324452, -22.882762, -62.260665, -10.313477]
---

# Municipios declarados MDEF 07/03/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipios_declarados_mdef_07032019_a4b7a45d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_07032019_a4b7a45d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_07032019_a4b7a45d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.324452, -22.882762, -62.260665, -10.313477]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_07032019_a4b7a45d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_07032019_a4b7a45d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_07032019_a4b7a45d`).
[^metadata]: Metadatos de geonode:municipios_declarados_mdef_07032019_a4b7a45d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_07032019_a4b7a45d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_07032019_a4b7a45d/datapackage.json`).
