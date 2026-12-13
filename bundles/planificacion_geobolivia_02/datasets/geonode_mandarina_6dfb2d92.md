---
type: "Dataset"
title: "Producción de Mandarina en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica de gran medida en el este de la zona de los Yungas del Norte. El 89% de la producción de mandarina se encu…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mandarina_6dfb2d92"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mandarina_6dfb2d92)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mandarina_6dfb2d92/metadata.json"
    title: "Metadatos de geonode:mandarina_6dfb2d92 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mandarina_6dfb2d92/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Mandarina en el Departamento de La Paz"
    alt_label:
      - "geonode:mandarina_6dfb2d92"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mandarina_6dfb2d92"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mandarina_6dfb2d92/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 681905
      sha256: "9e0a59309d04d91a705c2b5211a05b4754d256baa64717baf26ac5f62dcc1be9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mandarina_6dfb2d92/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1953715
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mandarina_6dfb2d92/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 125229
      sha256: "361a9782fdaef674aeec22dfa8f15f477f87faf818d117b9edbef4c277a11182"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mandarina_6dfb2d92/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mandarina_6dfb2d92/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mandarina_6dfb2d92/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -11.849681]
---

# Producción de Mandarina en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica de gran medida en el este de la zona de los Yungas del Norte. El 89% de la producción de mandarina se encuentra en cuatro municipios (Caranavi, Coroico, Palos Blancos y Alto Beni), donde, con el 62% de la producción sobresale el municipio de Caranvi.

## Ficha técnica

- **Capa original:** `geonode:mandarina_6dfb2d92`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mandarina_6dfb2d92`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mandarina_6dfb2d92)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mandarina_6dfb2d92/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mandarina_6dfb2d92) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mandarina_6dfb2d92`).
[^metadata]: Metadatos de geonode:mandarina_6dfb2d92 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mandarina_6dfb2d92/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mandarina_6dfb2d92/datapackage.json`).
