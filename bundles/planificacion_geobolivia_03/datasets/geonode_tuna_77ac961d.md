---
type: "Dataset"
title: "Producción de Tuna en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de los Yungas del Norte, los Valles Cerrados y el Altiplano del Departamento. La zona de mayor producción potencial se ubica en la zona de los Valles Cerrados, al sur-este principalmente. Se extiende al nor-oeste de los Valles Cerrad…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tuna_77ac961d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tuna_77ac961d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tuna_77ac961d/metadata.json"
    title: "Metadatos de geonode:tuna_77ac961d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tuna_77ac961d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Tuna en el Departamento de La Paz"
    alt_label:
      - "geonode:tuna_77ac961d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tuna_77ac961d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tuna_77ac961d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 321995
      sha256: "f851dbb30400c26c3734afd0666f0e9a7aefcee0d5804ed39c565bfa86cb5b69"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tuna_77ac961d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 727004
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tuna_77ac961d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87893
      sha256: "34179879c682e860d6c993832afee53bcd24da06ff7a29f059d5621326376ca8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tuna_77ac961d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tuna_77ac961d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tuna_77ac961d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.192143, -17.591752, -67.073767, -13.949214]
---

# Producción de Tuna en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de los Yungas del Norte, los Valles Cerrados y el Altiplano del Departamento. La zona de mayor producción potencial se ubica en la zona de los Valles Cerrados, al sur-este principalmente. Se extiende al nor-oeste de los Valles Cerrados, oeste y sur de los Yungas del Norte, como también el este del Altiplano Central. Los municipios de Sapahaqui, Mecapaca y Luribay, son los tres municipios más representativos por su producción que alcanza el 95% de la producción total. Es significativamente importante la producción del municipio de Sapahaqui que de manera individual produce el 70% de tuna en el departamento.

## Ficha técnica

- **Capa original:** `geonode:tuna_77ac961d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tuna_77ac961d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tuna_77ac961d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-69.192143, -17.591752, -67.073767, -13.949214]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tuna_77ac961d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tuna_77ac961d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tuna_77ac961d`).
[^metadata]: Metadatos de geonode:tuna_77ac961d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tuna_77ac961d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tuna_77ac961d/datapackage.json`).
