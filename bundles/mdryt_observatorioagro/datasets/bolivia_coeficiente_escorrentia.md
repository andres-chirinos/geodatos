---
type: "Dataset"
title: "coeficiente_escorrentia"
description: "Capa vectorial bolivia:coeficiente_escorrentia de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_coeficiente_escorrentia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_coeficiente_escorrentia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_coeficiente_escorrentia/metadata.json"
    title: "Metadatos de bolivia:coeficiente_escorrentia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_coeficiente_escorrentia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "coeficiente_escorrentia"
    alt_label:
      - "bolivia:coeficiente_escorrentia"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_coeficiente_escorrentia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_coeficiente_escorrentia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1219547
      sha256: "a284538e38b2256eafa1f45cf452c62f382599214a45533ea49cd650e8644dfd"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_coeficiente_escorrentia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3476960
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_coeficiente_escorrentia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 321943
      sha256: "b58cac944233f9533ae1da3d261617dd11f12814c2045afaa6bcb0c6c32f831b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_coeficiente_escorrentia/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_coeficiente_escorrentia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_coeficiente_escorrentia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.035251, -22.88048, -57.691599, -9.669758]
---

# coeficiente_escorrentia

Capa vectorial bolivia:coeficiente_escorrentia de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:coeficiente_escorrentia`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_coeficiente_escorrentia`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_coeficiente_escorrentia)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-70.035251, -22.88048, -57.691599, -9.669758]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_coeficiente_escorrentia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_coeficiente_escorrentia) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_coeficiente_escorrentia`).
[^metadata]: Metadatos de bolivia:coeficiente_escorrentia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_coeficiente_escorrentia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_coeficiente_escorrentia/datapackage.json`).
