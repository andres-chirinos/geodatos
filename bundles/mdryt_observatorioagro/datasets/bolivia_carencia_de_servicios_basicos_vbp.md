---
type: "Dataset"
title: "Carencia_de_servicios_basicos_VBP"
description: "Capa vectorial bolivia:Carencia_de_servicios_basicos_VBP de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdryt_observatorioagro"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_carencia_de_servicios_basicos_vbp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_carencia_de_servicios_basicos_vbp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_carencia_de_servicios_basicos_vbp/metadata.json"
    title: "Metadatos de bolivia:Carencia_de_servicios_basicos_VBP en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_carencia_de_servicios_basicos_vbp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Carencia_de_servicios_basicos_VBP"
    alt_label:
      - "bolivia:Carencia_de_servicios_basicos_VBP"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_carencia_de_servicios_basicos_vbp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_carencia_de_servicios_basicos_vbp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7035381
      sha256: "08a29c613c8ba8e94dea1ffc2ea1804169869bfa6d51444108d553e49785baea"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_carencia_de_servicios_basicos_vbp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26922750
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_carencia_de_servicios_basicos_vbp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2682481
      sha256: "a65e3f8fe931e19cbd305acd6353ff3d0ab459623a7a6315a44e829015f8a54f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdryt_observatorioagro.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_carencia_de_servicios_basicos_vbp/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_carencia_de_servicios_basicos_vbp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_carencia_de_servicios_basicos_vbp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643693, -22.906568, -57.454508, -9.670667]
---

# Carencia_de_servicios_basicos_VBP

Capa vectorial bolivia:Carencia_de_servicios_basicos_VBP de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:Carencia_de_servicios_basicos_VBP`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_carencia_de_servicios_basicos_vbp`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_carencia_de_servicios_basicos_vbp)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1314
- **Extensión WGS84:** `[-69.643693, -22.906568, -57.454508, -9.670667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_carencia_de_servicios_basicos_vbp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_carencia_de_servicios_basicos_vbp) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_carencia_de_servicios_basicos_vbp`).
[^metadata]: Metadatos de bolivia:Carencia_de_servicios_basicos_VBP en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_carencia_de_servicios_basicos_vbp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_carencia_de_servicios_basicos_vbp/datapackage.json`).
