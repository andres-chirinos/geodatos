---
type: "Dataset"
title: "CULTIVOS_AGRICOLAS_LIMITADO"
description: "Capa vectorial ppbr:CULTIVOS_AGRICOLAS_LIMITADO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_limitado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_limitado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_limitado/metadata.json"
    title: "Metadatos de ppbr:CULTIVOS_AGRICOLAS_LIMITADO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_limitado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CULTIVOS_AGRICOLAS_LIMITADO"
    alt_label:
      - "ppbr:CULTIVOS_AGRICOLAS_LIMITADO"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_limitado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_limitado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51350
      sha256: "d51fadf4ed1a13932260561d106ab152f7d1b1a87ba2923e07f344faf87380f9"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_limitado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 132306
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_limitado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31600
      sha256: "03fc4328ba0b5a67428d746064821dcde69e449545d60b089681a027afe4f738"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_limitado/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_limitado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_limitado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.765951, -18.095518, -64.639934, -17.439988]
---

# CULTIVOS_AGRICOLAS_LIMITADO

Capa vectorial ppbr:CULTIVOS_AGRICOLAS_LIMITADO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:CULTIVOS_AGRICOLAS_LIMITADO`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_limitado`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_limitado)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-66.765951, -18.095518, -64.639934, -17.439988]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_limitado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_limitado) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_limitado`).
[^metadata]: Metadatos de ppbr:CULTIVOS_AGRICOLAS_LIMITADO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_limitado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_limitado/datapackage.json`).
