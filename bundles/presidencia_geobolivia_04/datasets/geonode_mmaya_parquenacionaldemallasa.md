---
type: "Dataset"
title: "Parque Nacional de Mallasa - GAM La Paz"
description: "Información geográfica del Parque Nacional de Mallasa, a través del Decreto Supremo Nº 10125 de fecha 18 de febrero de 1972, se transfiere el parque a la municipalidad de La Paz, con todo sus usos, costumbres y servidumbres, servicio de agua potable existente con instalaciones actuales; construccio…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenacionaldemallasa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenacionaldemallasa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenacionaldemallasa/metadata.json"
    title: "Metadatos de geonode:mmaya_parquenacionaldemallasa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenacionaldemallasa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Parque Nacional de Mallasa - GAM La Paz"
    alt_label:
      - "geonode:mmaya_parquenacionaldemallasa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenacionaldemallasa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenacionaldemallasa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5426
      sha256: "1c2519a5a6dcbc84257f4a8cf19b23dac9c1af11ee00329eb7bb41c89d237716"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenacionaldemallasa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2343
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenacionaldemallasa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17403
      sha256: "4e25c9d34a3af6db3d452b3cc9b87554417729a2064bc2a033ade181dbc22ba4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenacionaldemallasa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenacionaldemallasa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenacionaldemallasa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.08787, -16.586504, -68.07091, -16.566695]
---

# Parque Nacional de Mallasa - GAM La Paz

Información geográfica del Parque Nacional de Mallasa, a través del Decreto Supremo Nº 10125 de fecha 18 de febrero de 1972, se transfiere el parque a la municipalidad de La Paz, con todo sus usos, costumbres y servidumbres, servicio de agua potable existente con instalaciones actuales; construcciones y muebles que lo guarnece, así como el privilegio de uso de las aguas del río Choqueyapu y riachuelo de Achocalla.

## Ficha técnica

- **Capa original:** `geonode:mmaya_parquenacionaldemallasa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenacionaldemallasa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenacionaldemallasa)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.08787, -16.586504, -68.07091, -16.566695]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenacionaldemallasa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenacionaldemallasa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenacionaldemallasa`).
[^metadata]: Metadatos de geonode:mmaya_parquenacionaldemallasa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenacionaldemallasa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenacionaldemallasa/datapackage.json`).
