---
type: "Dataset"
title: "Salares y Lagunas a Nivel Nacional"
description: "El mapa presenta la ubicación y clasificación de los salares bolivianos, evidenciando su predominancia en los departamentos de Oruro y Potosí."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl/metadata.json"
    title: "Metadatos de infospie:layer_salares_y_lagunas_a_nivel_nacional_dhcsl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Salares y Lagunas a Nivel Nacional"
    alt_label:
      - "infospie:layer_salares_y_lagunas_a_nivel_nacional_dhcsl"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14079
      sha256: "d141ad6c054a18c918364259c59afb0f4578b0739ab10b89eda2758025a76a57"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27975
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28682
      sha256: "b649d5475f848ea762991c133879d2ea44b85ccdfece33eb975de61366f29ad3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.009451, -22.650836, -66.770712, -17.989192]
---

# Salares y Lagunas a Nivel Nacional

El mapa presenta la ubicación y clasificación de los salares bolivianos, evidenciando su predominancia en los departamentos de Oruro y Potosí.

## Ficha técnica

- **Capa original:** `infospie:layer_salares_y_lagunas_a_nivel_nacional_dhcsl`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-69.009451, -22.650836, -66.770712, -17.989192]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl`).
[^metadata]: Metadatos de infospie:layer_salares_y_lagunas_a_nivel_nacional_dhcsl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salares_y_lagunas_a_nivel_nacional_dhcsl/datapackage.json`).
