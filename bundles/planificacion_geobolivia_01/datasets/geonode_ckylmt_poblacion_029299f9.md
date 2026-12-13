---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Poblaciones, Bolivia"
description: "Información geoespacial de las poblaciones (comunidades) que se localizan en el área de intervención de la Cuenca Katari y Lago Menor del Titicaca, información recopilada del censo de población y vivienda INE 2012. Dato del Viceministerio de Recursos Hídricos y Riego agosto 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_poblacion_029299f9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_poblacion_029299f9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_poblacion_029299f9/metadata.json"
    title: "Metadatos de geonode:ckylmt_poblacion_029299f9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_poblacion_029299f9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Poblaciones, Bolivia"
    alt_label:
      - "geonode:ckylmt_poblacion_029299f9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_poblacion_029299f9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_poblacion_029299f9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37554
      sha256: "20af242efb3b717202e496cab9a925a30d7fc4b7d6af32f46ebf715ee7194a0d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_poblacion_029299f9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 234865
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_poblacion_029299f9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52680
      sha256: "f07848e6c1eddd6176002f9e42fe446054ac018f894ad11345e842c54be75cdd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_poblacion_029299f9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_poblacion_029299f9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_poblacion_029299f9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.205479, -17.051133, -68.088832, -15.988088]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Poblaciones, Bolivia

Información geoespacial de las poblaciones (comunidades) que se localizan en el área de intervención de la Cuenca Katari y Lago Menor del Titicaca, información recopilada del censo de población y vivienda INE 2012. Dato del Viceministerio de Recursos Hídricos y Riego agosto 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_poblacion_029299f9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_poblacion_029299f9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_poblacion_029299f9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 584
- **Extensión WGS84:** `[-69.205479, -17.051133, -68.088832, -15.988088]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_poblacion_029299f9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_poblacion_029299f9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_poblacion_029299f9`).
[^metadata]: Metadatos de geonode:ckylmt_poblacion_029299f9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_poblacion_029299f9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_poblacion_029299f9/datapackage.json`).
