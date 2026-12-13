---
type: "Dataset"
title: "PTAR según cuerpo receptor"
description: "Muestra las Plantas de tratamiento de aguas residuales, según cuerpo receptor."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ptar_segun_cuerpo_receptor_ufjda"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_ptar_segun_cuerpo_receptor_ufjda)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ptar_segun_cuerpo_receptor_ufjda/metadata.json"
    title: "Metadatos de infospie:layer_ptar_segun_cuerpo_receptor_ufjda en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ptar_segun_cuerpo_receptor_ufjda/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PTAR según cuerpo receptor"
    alt_label:
      - "infospie:layer_ptar_segun_cuerpo_receptor_ufjda"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_ptar_segun_cuerpo_receptor_ufjda"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ptar_segun_cuerpo_receptor_ufjda/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19722
      sha256: "c72f83341c3b71887e71b4bea6147d29750d9be22d811db09f6338464dbe54d5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ptar_segun_cuerpo_receptor_ufjda/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 91792
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ptar_segun_cuerpo_receptor_ufjda/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38335
      sha256: "ebd7460c62992761d8cef67c72a7b529f7dff7db3bec610cafdd314c5ea3c16b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ptar_segun_cuerpo_receptor_ufjda/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ptar_segun_cuerpo_receptor_ufjda/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ptar_segun_cuerpo_receptor_ufjda/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.435988, -22.75769, -58.615718, -10.806352]
---

# PTAR según cuerpo receptor

Muestra las Plantas de tratamiento de aguas residuales, según cuerpo receptor.

## Ficha técnica

- **Capa original:** `infospie:layer_ptar_segun_cuerpo_receptor_ufjda`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_ptar_segun_cuerpo_receptor_ufjda`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ptar_segun_cuerpo_receptor_ufjda)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 246
- **Extensión WGS84:** `[-69.435988, -22.75769, -58.615718, -10.806352]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ptar_segun_cuerpo_receptor_ufjda/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_ptar_segun_cuerpo_receptor_ufjda) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ptar_segun_cuerpo_receptor_ufjda`).
[^metadata]: Metadatos de infospie:layer_ptar_segun_cuerpo_receptor_ufjda en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ptar_segun_cuerpo_receptor_ufjda/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ptar_segun_cuerpo_receptor_ufjda/datapackage.json`).
