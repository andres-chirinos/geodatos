---
type: "Dataset"
title: "oxymycterusinca"
description: "Capa vectorial geonode:oxymycterusinca de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterusinca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oxymycterusinca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterusinca/metadata.json"
    title: "Metadatos de geonode:oxymycterusinca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterusinca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "oxymycterusinca"
    alt_label:
      - "geonode:oxymycterusinca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oxymycterusinca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterusinca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1090624
      sha256: "5310824dbd6e952c41747a65809755fcfb0fba7566838c9cae4a96c2373c37f1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterusinca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31719669
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterusinca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2208510
      sha256: "6b84d0d40a2db673e74c8a51ecbaae95c760c18dc50f4713f95014ae310801c1"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterusinca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterusinca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterusinca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.141661, -19.816665, -63.216661, -2.066664]
---

# oxymycterusinca

Capa vectorial geonode:oxymycterusinca de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:oxymycterusinca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oxymycterusinca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterusinca)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38724
- **Extensión WGS84:** `[-80.141661, -19.816665, -63.216661, -2.066664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterusinca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oxymycterusinca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterusinca`).
[^metadata]: Metadatos de geonode:oxymycterusinca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterusinca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterusinca/datapackage.json`).
