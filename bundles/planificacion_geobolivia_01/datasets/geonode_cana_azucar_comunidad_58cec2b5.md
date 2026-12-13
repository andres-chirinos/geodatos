---
type: "Dataset"
title: "Caña azucar comunidad"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cana_azucar_comunidad_58cec2b5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cana_azucar_comunidad_58cec2b5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cana_azucar_comunidad_58cec2b5/metadata.json"
    title: "Metadatos de geonode:cana_azucar_comunidad_58cec2b5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cana_azucar_comunidad_58cec2b5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Caña azucar comunidad"
    alt_label:
      - "geonode:cana_azucar_comunidad_58cec2b5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cana_azucar_comunidad_58cec2b5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cana_azucar_comunidad_58cec2b5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 169604
      sha256: "d792a981abb27db1193b431d7a56052fe921fe9117a1eb4724c1601e003aba0e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cana_azucar_comunidad_58cec2b5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1008914
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cana_azucar_comunidad_58cec2b5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 164144
      sha256: "0920f54a8a9e63fa5d815bc09fc29dd025d210e664ecf24f1b9c6103f5303588"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cana_azucar_comunidad_58cec2b5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cana_azucar_comunidad_58cec2b5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cana_azucar_comunidad_58cec2b5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.276491, -22.851619, -57.823617, -10.057164]
---

# Caña azucar comunidad

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:cana_azucar_comunidad_58cec2b5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cana_azucar_comunidad_58cec2b5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cana_azucar_comunidad_58cec2b5)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1830
- **Extensión WGS84:** `[-69.276491, -22.851619, -57.823617, -10.057164]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cana_azucar_comunidad_58cec2b5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cana_azucar_comunidad_58cec2b5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cana_azucar_comunidad_58cec2b5`).
[^metadata]: Metadatos de geonode:cana_azucar_comunidad_58cec2b5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cana_azucar_comunidad_58cec2b5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cana_azucar_comunidad_58cec2b5/datapackage.json`).
