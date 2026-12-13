---
type: "Dataset"
title: "Asociación de Gobiernos Autónomos Municipales de Cochabamba (AMDECO)_ Bolivia 2018"
description: "El mapa muestra la Asociación de Gobiernos Autónomos Municipales de Cochabamba (AMDECO), conformada por 5 regiones y 47 municipios. Región Metropolitana (comprende 7 Gobiernos Municipales: Cochabamba, Colcapirhua, Quillacollo, Sacaba, Sipe Sipe, Tiquipaya y Vinto). Región Valles (15 Municipios: Pun…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_cochabamba_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_region_cochabamba_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_cochabamba_2018/metadata.json"
    title: "Metadatos de geonode:region_cochabamba_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_cochabamba_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Asociación de Gobiernos Autónomos Municipales de Cochabamba (AMDECO)_ Bolivia 2018"
    alt_label:
      - "geonode:region_cochabamba_2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_region_cochabamba_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_cochabamba_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 729646
      sha256: "46a0c5c2d4d3bdfbfa5a45e21f16046066bb6d43346b586e3cb843cde9faecdb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_cochabamba_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1988071
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_cochabamba_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 179708
      sha256: "3b1be89f43e6cecf26946f0ea36fbe18c4f0edfb02224f28b3cc8830d36320cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_cochabamba_2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_cochabamba_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_cochabamba_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.005742, -18.681806, -64.234106, -15.779917]
---

# Asociación de Gobiernos Autónomos Municipales de Cochabamba (AMDECO)_ Bolivia 2018

El mapa muestra la Asociación de Gobiernos Autónomos Municipales de Cochabamba (AMDECO), conformada por 5 regiones y 47 municipios. Región Metropolitana (comprende 7 Gobiernos Municipales: Cochabamba, Colcapirhua, Quillacollo, Sacaba, Sipe Sipe, Tiquipaya y Vinto). Región Valles (15 Municipios: Punata, Capinota, Santivañez, Arani, Villa Rivero, Cliza, Toco, Tolata, Tarata, Anzaldo, Sacabamba, Arbieto, Tacahi, Villa Gualberto Villarroel - Cuchumuela y San Benito). Región Trópico ( 6 Municipios: Entre Ríos, Shinahota, Colomi, Puerto Villarroel, Villa Tunari y Chimoré). Región Cono Sur (11 Municipios: Vacas, Tiraque, Alalay, Mizque, Aiquile, Vila Vila, Pojo, Omereque, Totora, Pocoma y Pasorapa). Región Andina (8 Municipios: Bolivar, Cocapata, Independencia, Morochata, Tapacarí, Sicaya y Arque). La misión de AMDECO es: Representar los intereses de los Gobiernos Autónomos Municipales del Departamento de Cochabamba y fortalecer sus capacidades de gestión municipal para el desarrollo local y de su Autonomía. Los límites municipales solo son de carácter referencial. Información obtenida de AMDECO a julio del 2018.

## Ficha técnica

- **Capa original:** `geonode:region_cochabamba_2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_region_cochabamba_2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_cochabamba_2018)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-67.005742, -18.681806, -64.234106, -15.779917]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_cochabamba_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_region_cochabamba_2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_cochabamba_2018`).
[^metadata]: Metadatos de geonode:region_cochabamba_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_cochabamba_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_cochabamba_2018/datapackage.json`).
