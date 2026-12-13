---
type: "Dataset"
title: "Localización Sitios Ramsar en Bolivia (2020)"
description: "La información muestra la localización de los sitios Ramsar que se hallan en el territorio nacional, un sitio Ramsar es un humedal, los humedales son vitales para la supervivencia humana, son uno de los entornos más productivos del mundo, y son cunas de diversidad biológica y fuentes de agua y prod…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sitios_ramsar_42de02e4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sitios_ramsar_42de02e4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sitios_ramsar_42de02e4/metadata.json"
    title: "Metadatos de geonode:sitios_ramsar_42de02e4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sitios_ramsar_42de02e4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Sitios Ramsar en Bolivia (2020)"
    alt_label:
      - "geonode:sitios_ramsar_42de02e4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_sitios_ramsar_42de02e4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sitios_ramsar_42de02e4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 277850
      sha256: "7d012ab273201e08b6e36ea36418c707ec6dcb8c72b5cd0a3e67399b3caf5fcb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sitios_ramsar_42de02e4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 535562
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sitios_ramsar_42de02e4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70323
      sha256: "af805d9fa34a9b854ce534c024ed7a4ac02aba829110c794a1d802dc7c972c65"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sitios_ramsar_42de02e4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sitios_ramsar_42de02e4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sitios_ramsar_42de02e4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.419866, -22.906568, -57.454433, -10.466793]
---

# Localización Sitios Ramsar en Bolivia (2020)

La información muestra la localización de los sitios Ramsar que se hallan en el territorio nacional, un sitio Ramsar es un humedal, los humedales son vitales para la supervivencia humana, son uno de los entornos más productivos del mundo, y son cunas de diversidad biológica y fuentes de agua y productividad primaria de las que innumerables especies vegetales y animales dependen para subsistir. Designado como de importancia internacional bajo la Convención de Ramsar, identifica humedales de importancia internacional, especialmente aquellos que proporcionan hábitat para aves acuáticas. Información obtenida del Viceministerio de Medio Ambiente, Biodiversidad, Cambios Climáticos y Gestión y Desarrollo Forestal a fecha septiembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:sitios_ramsar_42de02e4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_sitios_ramsar_42de02e4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sitios_ramsar_42de02e4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-69.419866, -22.906568, -57.454433, -10.466793]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sitios_ramsar_42de02e4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sitios_ramsar_42de02e4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sitios_ramsar_42de02e4`).
[^metadata]: Metadatos de geonode:sitios_ramsar_42de02e4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sitios_ramsar_42de02e4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sitios_ramsar_42de02e4/datapackage.json`).
