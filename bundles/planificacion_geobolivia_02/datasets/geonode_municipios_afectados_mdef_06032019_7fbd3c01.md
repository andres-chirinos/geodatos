---
type: "Dataset"
title: "Municipios afectados MDEF 06/03/2019"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_06032019_7fbd3c01"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_06032019_7fbd3c01)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_06032019_7fbd3c01/metadata.json"
    title: "Metadatos de geonode:municipios_afectados_mdef_06032019_7fbd3c01 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_06032019_7fbd3c01/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios afectados MDEF 06/03/2019"
    alt_label:
      - "geonode:municipios_afectados_mdef_06032019_7fbd3c01"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_06032019_7fbd3c01"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_06032019_7fbd3c01/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2148972
      sha256: "fe4a5dfbbd0576fc0ca1341094db41502a4182fda17b37b16be55193ecb0cba7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_06032019_7fbd3c01/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5327363
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_06032019_7fbd3c01/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 217042
      sha256: "8c53b08d52bd861dbf47bced34322d409cea5b7b860a5c0b4db64910b9b05ccc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_06032019_7fbd3c01/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_06032019_7fbd3c01/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_06032019_7fbd3c01/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.142341, -22.56565, -62.807479, -11.849681]
---

# Municipios afectados MDEF 06/03/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipios_afectados_mdef_06032019_7fbd3c01`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_06032019_7fbd3c01`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_06032019_7fbd3c01)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 69
- **Extensión WGS84:** `[-69.142341, -22.56565, -62.807479, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_06032019_7fbd3c01/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_06032019_7fbd3c01) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_06032019_7fbd3c01`).
[^metadata]: Metadatos de geonode:municipios_afectados_mdef_06032019_7fbd3c01 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_06032019_7fbd3c01/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_06032019_7fbd3c01/datapackage.json`).
