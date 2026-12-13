---
type: "Dataset"
title: "Amenaza de Zonas Sísmicas"
description: "El mapa presenta el territorio con propensión a zonas sísmicas clasificadas en la aceleración sísmica que sufre la superficie del suelo en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_zonas_sismicas_4wbpe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_zonas_sismicas_4wbpe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_zonas_sismicas_4wbpe/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_zonas_sismicas_4wbpe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_zonas_sismicas_4wbpe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de Zonas Sísmicas"
    alt_label:
      - "infospie:layer_amenaza_de_zonas_sismicas_4wbpe"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_zonas_sismicas_4wbpe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_zonas_sismicas_4wbpe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7930030
      sha256: "b6ced71fec883fce9a8bb506fb9efeb4dad31cfce6596a1ecad1269888f203f4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_zonas_sismicas_4wbpe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27277139
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_zonas_sismicas_4wbpe/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2203800
      sha256: "668de73c0c79bf3d6e3b87719e8edadd14aa57daa1511447de36b46c7aad9b34"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_zonas_sismicas_4wbpe/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_zonas_sismicas_4wbpe/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_zonas_sismicas_4wbpe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645725, -22.906851, -57.454848, -9.669756]
---

# Amenaza de Zonas Sísmicas

El mapa presenta el territorio con propensión a zonas sísmicas clasificadas en la aceleración sísmica que sufre la superficie del suelo en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_zonas_sismicas_4wbpe`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_zonas_sismicas_4wbpe`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_zonas_sismicas_4wbpe)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3376
- **Extensión WGS84:** `[-69.645725, -22.906851, -57.454848, -9.669756]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_zonas_sismicas_4wbpe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_zonas_sismicas_4wbpe) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_zonas_sismicas_4wbpe`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_zonas_sismicas_4wbpe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_zonas_sismicas_4wbpe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_zonas_sismicas_4wbpe/datapackage.json`).
