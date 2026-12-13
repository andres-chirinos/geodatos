---
type: "Dataset"
title: "Municipios declarados MDEF 23/04/2019"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_23042019_ad4c8429"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_23042019_ad4c8429)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_23042019_ad4c8429/metadata.json"
    title: "Metadatos de geonode:municipios_declarados_mdef_23042019_ad4c8429 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_23042019_ad4c8429/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios declarados MDEF 23/04/2019"
    alt_label:
      - "geonode:municipios_declarados_mdef_23042019_ad4c8429"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_23042019_ad4c8429"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_23042019_ad4c8429/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3187543
      sha256: "fc1051ed75cb8a579a4350e080184e81533c8e28892bb1915a2166a26ebb722c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_23042019_ad4c8429/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8426899
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_23042019_ad4c8429/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 500296
      sha256: "788221aed3f1337fcfca9dee3ba8b990566b1e7af544f8bac1a6019695b5c19b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_23042019_ad4c8429/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_23042019_ad4c8429/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_23042019_ad4c8429/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -22.882762, -58.870367, -10.313477]
---

# Municipios declarados MDEF 23/04/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipios_declarados_mdef_23042019_ad4c8429`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_23042019_ad4c8429`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_23042019_ad4c8429)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 115
- **Extensión WGS84:** `[-69.468839, -22.882762, -58.870367, -10.313477]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_23042019_ad4c8429/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_23042019_ad4c8429) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_23042019_ad4c8429`).
[^metadata]: Metadatos de geonode:municipios_declarados_mdef_23042019_ad4c8429 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_23042019_ad4c8429/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_23042019_ad4c8429/datapackage.json`).
