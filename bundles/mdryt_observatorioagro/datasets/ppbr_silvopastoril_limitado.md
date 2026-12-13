---
type: "Dataset"
title: "SILVOPASTORIL_LIMITADO"
description: "Capa vectorial ppbr:SILVOPASTORIL_LIMITADO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril_limitado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril_limitado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril_limitado/metadata.json"
    title: "Metadatos de ppbr:SILVOPASTORIL_LIMITADO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril_limitado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SILVOPASTORIL_LIMITADO"
    alt_label:
      - "ppbr:SILVOPASTORIL_LIMITADO"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril_limitado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril_limitado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 718175
      sha256: "6a730b08a5235e2b3b45e4ec9e7fbaad015e7084e88561f02dede1f5aec56d6a"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril_limitado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1460698
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril_limitado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 133452
      sha256: "5ba2a95e7ab26ac25afcecbf336a728b81b5960b45fe8c0372883eb3111db0cb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril_limitado/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril_limitado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril_limitado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.226169, -20.882257, -63.38836, -19.506857]
---

# SILVOPASTORIL_LIMITADO

Capa vectorial ppbr:SILVOPASTORIL_LIMITADO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:SILVOPASTORIL_LIMITADO`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril_limitado`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril_limitado)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-64.226169, -20.882257, -63.38836, -19.506857]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril_limitado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril_limitado) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril_limitado`).
[^metadata]: Metadatos de ppbr:SILVOPASTORIL_LIMITADO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril_limitado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril_limitado/datapackage.json`).
