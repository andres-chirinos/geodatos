---
type: "Dataset"
title: "Sitios Ramsar"
description: "La información muestra la localización de los sitios Ramsar que se hallan en el territorio nacional, un sitio Ramsar es un humedal, los humedales son vitales para la supervivencia humana, son uno de los entornos más productivos del mundo."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_ramsar_kev9o"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_ramsar_kev9o)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_ramsar_kev9o/metadata.json"
    title: "Metadatos de infospie:layer_sitios_ramsar_kev9o en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_ramsar_kev9o/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sitios Ramsar"
    alt_label:
      - "infospie:layer_sitios_ramsar_kev9o"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_ramsar_kev9o"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_ramsar_kev9o/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1217966
      sha256: "a6dd49c4a8d17949daa3be3910c3cdef61541b11980bec1347cc14d656f708d8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_ramsar_kev9o/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3697793
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_ramsar_kev9o/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 163164
      sha256: "1a582103bdde9c405770514e847f0e68aafefec9e5decbd888e1424a4df01efb"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_ramsar_kev9o/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_ramsar_kev9o/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_ramsar_kev9o/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.413406, -22.897144, -57.454434, -10.466793]
---

# Sitios Ramsar

La información muestra la localización de los sitios Ramsar que se hallan en el territorio nacional, un sitio Ramsar es un humedal, los humedales son vitales para la supervivencia humana, son uno de los entornos más productivos del mundo.

## Ficha técnica

- **Capa original:** `infospie:layer_sitios_ramsar_kev9o`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_ramsar_kev9o`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_ramsar_kev9o)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 155
- **Extensión WGS84:** `[-69.413406, -22.897144, -57.454434, -10.466793]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_ramsar_kev9o/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_ramsar_kev9o) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_ramsar_kev9o`).
[^metadata]: Metadatos de infospie:layer_sitios_ramsar_kev9o en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_ramsar_kev9o/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_ramsar_kev9o/datapackage.json`).
