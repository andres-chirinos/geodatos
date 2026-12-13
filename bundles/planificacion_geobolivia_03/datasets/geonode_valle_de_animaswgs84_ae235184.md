---
type: "Dataset"
title: "Valle de las Animas en el Municipio de La Paz (2013)"
description: "El Valle de la Luna es una sección donde la erosión ha consumido la parte superior de una montaña. No siendo el suelo sólido, arcilla en vez de roca, con el transcurso de los siglos los elementos han creado una obra de arte algo diferente. Es como un desierto de estalagmitas. Es igual a otra zona d…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_valle_de_animaswgs84_ae235184"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_valle_de_animaswgs84_ae235184)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_valle_de_animaswgs84_ae235184/metadata.json"
    title: "Metadatos de geonode:valle_de_animaswgs84_ae235184 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_valle_de_animaswgs84_ae235184/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Valle de las Animas en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:valle_de_animaswgs84_ae235184"
      - "geodatosbolivia_planificacion_geobolivia_geonode_valle_de_animaswgs84_ae235184"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_valle_de_animaswgs84_ae235184/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32360
      sha256: "21fc7eb05a94c96fefaf517dd21b22e043e54763aeaee85794df8e7ddd8aa7f4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_valle_de_animaswgs84_ae235184/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 80747
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_valle_de_animaswgs84_ae235184/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23879
      sha256: "3b37697e70fe5184f9867295b717fdbb68aa792109fd68377856bc1c90f28b1f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_valle_de_animaswgs84_ae235184/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_valle_de_animaswgs84_ae235184/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_valle_de_animaswgs84_ae235184/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.045691, -16.545838, -68.007087, -16.502157]
---

# Valle de las Animas en el Municipio de La Paz (2013)

El Valle de la Luna es una sección donde la erosión ha consumido la parte superior de una montaña. No siendo el suelo sólido, arcilla en vez de roca, con el transcurso de los siglos los elementos han creado una obra de arte algo diferente. Es como un desierto de estalagmitas. Es igual a otra zona de La Paz, conocida como el Valle de las Ánimas. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:valle_de_animaswgs84_ae235184`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_valle_de_animaswgs84_ae235184`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_valle_de_animaswgs84_ae235184)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.045691, -16.545838, -68.007087, -16.502157]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_valle_de_animaswgs84_ae235184/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_valle_de_animaswgs84_ae235184) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_valle_de_animaswgs84_ae235184`).
[^metadata]: Metadatos de geonode:valle_de_animaswgs84_ae235184 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_valle_de_animaswgs84_ae235184/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_valle_de_animaswgs84_ae235184/datapackage.json`).
