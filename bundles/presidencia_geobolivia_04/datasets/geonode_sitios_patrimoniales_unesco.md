---
type: "Dataset"
title: "Patrimonios de la Humanidad de Bolivia_ UNESCO"
description: "El mapa muestra los siete (7) sitios patrimoniales de la humanidad ubicados en Bolivia declarados por la Organización de las Naciones Unidas para la Educación, la Ciencia y la Cultura (UNESCO) que es un organismo especializado del Sistema de las Naciones Unidas (ONU). los sitios muestran una rica h…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sitios_patrimoniales_unesco"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sitios_patrimoniales_unesco)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_patrimoniales_unesco/metadata.json"
    title: "Metadatos de geonode:sitios_patrimoniales_unesco en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_patrimoniales_unesco/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Patrimonios de la Humanidad de Bolivia_ UNESCO"
    alt_label:
      - "geonode:sitios_patrimoniales_unesco"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sitios_patrimoniales_unesco"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sitios_patrimoniales_unesco/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3631
      sha256: "6d60c3aeb3360aad136f3898c6ac109d0196888bda549d3a096de9eac2ba9fc9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sitios_patrimoniales_unesco/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2989
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sitios_patrimoniales_unesco/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19862
      sha256: "e3a8b1564e93eac72a9981598d7140a4bdbbfb63d454cf88a494f4829e696e18"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_patrimoniales_unesco/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_patrimoniales_unesco/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_patrimoniales_unesco/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.001819, -19.589323, -60.819263, -13.957393]
---

# Patrimonios de la Humanidad de Bolivia_ UNESCO

El mapa muestra los siete (7) sitios patrimoniales de la humanidad ubicados en Bolivia declarados por la Organización de las Naciones Unidas para la Educación, la Ciencia y la Cultura (UNESCO) que es un organismo especializado del Sistema de las Naciones Unidas (ONU). los sitios muestran una rica historia, diversidad cultural y belleza paisajística y son: Ciudad de Potosí (inscrito en 1987), Misiones Jesuíticas de Chiquitos (1990), Ciudad histórica de Sucre (1991), Fuerte de Samaipata (1998), Tiwanaku centro espiritual y político de la cultura Tiwanaku (2000), Parque Nacional Noel Kempff Mercado (2000), Qhapaq Ñan sistema vial andino (2014). Datos georeferenciados por GeoBolivia en base a la información de UNESCO y Ministerio de Culturas y Turismo.

## Ficha técnica

- **Capa original:** `geonode:sitios_patrimoniales_unesco`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sitios_patrimoniales_unesco`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sitios_patrimoniales_unesco)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-69.001819, -19.589323, -60.819263, -13.957393]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_patrimoniales_unesco/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sitios_patrimoniales_unesco) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sitios_patrimoniales_unesco`).
[^metadata]: Metadatos de geonode:sitios_patrimoniales_unesco en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_patrimoniales_unesco/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_patrimoniales_unesco/datapackage.json`).
