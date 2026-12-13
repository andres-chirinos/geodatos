---
type: "Dataset"
title: "Red vial principal de las ciudades de La Paz y El Alto (2011)"
description: "Información geoespacial de las principales vías de transitabilidad en las ciudades de La Paz y El Alto, siendo un rol preponderante en el crecimiento económico de estas ciudades. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_total_ajustada_e87ef30b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_vial_total_ajustada_e87ef30b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_total_ajustada_e87ef30b/metadata.json"
    title: "Metadatos de geonode:red_vial_total_ajustada_e87ef30b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_total_ajustada_e87ef30b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red vial principal de las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:red_vial_total_ajustada_e87ef30b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_red_vial_total_ajustada_e87ef30b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_total_ajustada_e87ef30b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 49132
      sha256: "cc69cdeff2cb87c0f9b27d8c43e29932a6af53059c727b6ff219e31ca3781c18"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_total_ajustada_e87ef30b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 138613
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_total_ajustada_e87ef30b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46711
      sha256: "dd30b9bbf52ba6abacae6dc2fb88de1e369f211ff82d270dc4defc14b346eed5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_total_ajustada_e87ef30b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_total_ajustada_e87ef30b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_total_ajustada_e87ef30b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.289504, -16.626907, -68.034275, -16.443832]
---

# Red vial principal de las ciudades de La Paz y El Alto (2011)

Información geoespacial de las principales vías de transitabilidad en las ciudades de La Paz y El Alto, siendo un rol preponderante en el crecimiento económico de estas ciudades. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:red_vial_total_ajustada_e87ef30b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_red_vial_total_ajustada_e87ef30b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_total_ajustada_e87ef30b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 107
- **Extensión WGS84:** `[-68.289504, -16.626907, -68.034275, -16.443832]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_total_ajustada_e87ef30b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_vial_total_ajustada_e87ef30b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_total_ajustada_e87ef30b`).
[^metadata]: Metadatos de geonode:red_vial_total_ajustada_e87ef30b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_total_ajustada_e87ef30b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_total_ajustada_e87ef30b/datapackage.json`).
