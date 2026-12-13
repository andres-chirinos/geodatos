---
type: "Dataset"
title: "Red Hidrométrica de la Armada Boliviana (2017)"
description: "La cobertura contiene las ubicaciones y características de cada una de las Estaciones de la Red Hidrométrica de la Armada Boliviana, monitoreada por el Servicio Nacional Hidrografía Naval (SNHN), situada en las Unidades Militares Navales; que reportan diariamente los niveles de agua de los cuerpos…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_hidro_2017_f1fcc5fb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_hidro_2017_f1fcc5fb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidro_2017_f1fcc5fb/metadata.json"
    title: "Metadatos de geonode:red_hidro_2017_f1fcc5fb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidro_2017_f1fcc5fb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Hidrométrica de la Armada Boliviana (2017)"
    alt_label:
      - "geonode:red_hidro_2017_f1fcc5fb"
      - "geodatosbolivia_planificacion_geobolivia_geonode_red_hidro_2017_f1fcc5fb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_hidro_2017_f1fcc5fb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13715
      sha256: "92ef995c2a604c4c57a7ef928a20ab35a8286a2c0019fc98df502dfc382a6178"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_hidro_2017_f1fcc5fb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35024
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_hidro_2017_f1fcc5fb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31620
      sha256: "6a2ac067febd40716a73fc7fb9ddc7655a8153b86023a66409d9aff6edafb959"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidro_2017_f1fcc5fb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidro_2017_f1fcc5fb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidro_2017_f1fcc5fb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.247936, -22.730144, -57.505883, -9.787692]
---

# Red Hidrométrica de la Armada Boliviana (2017)

La cobertura contiene las ubicaciones y características de cada una de las Estaciones de la Red Hidrométrica de la Armada Boliviana, monitoreada por el Servicio Nacional Hidrografía Naval (SNHN), situada en las Unidades Militares Navales; que reportan diariamente los niveles de agua de los cuerpos de agua navegables para realizar el monitoreo en las tres cuencas Hidrográficas de Bolivia.

## Ficha técnica

- **Capa original:** `geonode:red_hidro_2017_f1fcc5fb`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_red_hidro_2017_f1fcc5fb`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_hidro_2017_f1fcc5fb)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-69.247936, -22.730144, -57.505883, -9.787692]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidro_2017_f1fcc5fb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_hidro_2017_f1fcc5fb) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_hidro_2017_f1fcc5fb`).
[^metadata]: Metadatos de geonode:red_hidro_2017_f1fcc5fb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidro_2017_f1fcc5fb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidro_2017_f1fcc5fb/datapackage.json`).
