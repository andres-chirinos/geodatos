---
type: "Dataset"
title: "Area_Protegida_Departamental"
description: "Capa vectorial bolivia:Area_Protegida_Departamental de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_departamental"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_departamental)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_departamental/metadata.json"
    title: "Metadatos de bolivia:Area_Protegida_Departamental en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_departamental/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Area_Protegida_Departamental"
    alt_label:
      - "bolivia:Area_Protegida_Departamental"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_departamental"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_departamental/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 162438
      sha256: "1e314a86f696ec274d7b8fc23d7fd66258f800e8e989faf9212830853025bf11"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_departamental/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 439870
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_departamental/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50568
      sha256: "568a5ef956bf8ddbe33a2ea9b03353bdf3a46fa0466621124ccaaee12b4b9ade"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_departamental/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_departamental/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_departamental/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.536636, -21.503076, -58.959633, -9.671832]
---

# Area_Protegida_Departamental

Capa vectorial bolivia:Area_Protegida_Departamental de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:Area_Protegida_Departamental`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_departamental`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_departamental)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-68.536636, -21.503076, -58.959633, -9.671832]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_departamental/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_departamental) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_departamental`).
[^metadata]: Metadatos de bolivia:Area_Protegida_Departamental en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_departamental/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_departamental/datapackage.json`).
