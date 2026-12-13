---
type: "Dataset"
title: "Proyectos de construcción de viviendas solidarias_ 2012"
description: "El mapa presenta la distribución geográfica de puntos geodésicos (estándar WGS84) que corresponden al punto (medio) referencial de áreas donde se edifican las viviendas solidarias a cargo de la Agencia Estatal de Vivienda, institución pública descentralizada que tiene como finalidad diseñar y ejecu…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda/metadata.json"
    title: "Metadatos de geonode:proyectos_agencia_estatal_de_vivienda en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos de construcción de viviendas solidarias_ 2012"
    alt_label:
      - "geonode:proyectos_agencia_estatal_de_vivienda"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19716
      sha256: "0b87268a47660ea6d559943a6df18a63698b25fc02a0c7caaffef9311fe07506"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 88391
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36324
      sha256: "f0ebc8a0d3d7947bf61666aaca9167e714d30d283e06a52a05a6987a63fb9eaa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.511174, -22.016157, -57.798056, -10.822778]
---

# Proyectos de construcción de viviendas solidarias_ 2012

El mapa presenta la distribución geográfica de puntos geodésicos (estándar WGS84) que corresponden al punto (medio) referencial de áreas donde se edifican las viviendas solidarias a cargo de la Agencia Estatal de Vivienda, institución pública descentralizada que tiene como finalidad diseñar y ejecutar programas y/o proyectos estatales de vivienda y hábitat para “vivir bien”. Elaborado por la Agencia Estatal de Vivienda (AE Vivienda) con datos actualizados a diciembre de 2012 insertados en las bases de datos correspondientes.

## Ficha técnica

- **Capa original:** `geonode:proyectos_agencia_estatal_de_vivienda`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 141
- **Extensión WGS84:** `[-69.511174, -22.016157, -57.798056, -10.822778]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda`).
[^metadata]: Metadatos de geonode:proyectos_agencia_estatal_de_vivienda en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda/datapackage.json`).
