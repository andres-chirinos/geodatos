---
type: "Dataset"
title: "Producción de Zanahoria en el Departamento de La Paz"
description: "Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento.Las zonas de producción con potencial productivo de este cultivo se distribuyen principalmente en 3 áreas. La principal se ubica en la zona del Altiplano Central (centro), la segunda se ubica a…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09/metadata.json"
    title: "Metadatos de geonode:zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Zanahoria en el Departamento de La Paz"
    alt_label:
      - "geonode:zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09"
      - "geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1242242
      sha256: "d8cd1402864ea276baba5b2a9cc06339237bee98d9cf0397712636e845b367a1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3183035
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 188150
      sha256: "f3b068140a055fb967ad756ed2b85ad5594698c542c4f304830da15500145357"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -11.849681]
---

# Producción de Zanahoria en el Departamento de La Paz

Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento.Las zonas de producción con potencial productivo de este cultivo se distribuyen principalmente en 3 áreas. La principal se ubica en la zona del Altiplano Central (centro), la segunda se ubica al nor-oeste de la zona de los Valles Cerrados y una tercera se ubica hacia el sur-este de los Yungas del Norte. El municipio de Patacamaya es el principal, productor de zanahoria que de manera individual representa al 59% de la producción a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 67
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09`).
[^metadata]: Metadatos de geonode:zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be_512b6c09/datapackage.json`).
