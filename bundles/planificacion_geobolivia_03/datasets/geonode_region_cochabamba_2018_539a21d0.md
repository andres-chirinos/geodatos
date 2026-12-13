---
type: "Dataset"
title: "Asociación de Gobiernos Autónomos Municipales de Cochabamba (AMDECO), Bolivia (2018)"
description: "La Asociación de Gobiernos Autónomos Municipales de Cochabamba (AMDECO), conformada por 5 regiones y 47 municipios. Región Metropolitana (comprende 7 Gobiernos Municipales: Cochabamba, Colcapirhua, Quillacollo, Sacaba, Sipe Sipe, Tiquipaya y Vinto). Región Valles (15 Municipios: Punata, Capinota, S…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_cochabamba_2018_539a21d0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_cochabamba_2018_539a21d0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_cochabamba_2018_539a21d0/metadata.json"
    title: "Metadatos de geonode:region_cochabamba_2018_539a21d0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_cochabamba_2018_539a21d0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Asociación de Gobiernos Autónomos Municipales de Cochabamba (AMDECO), Bolivia (2018)"
    alt_label:
      - "geonode:region_cochabamba_2018_539a21d0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_region_cochabamba_2018_539a21d0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_cochabamba_2018_539a21d0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 662131
      sha256: "e02fc89d59f115d7d57915fbda0150ec33d76f3f01bf6f1d7d481135e35c6e7b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_cochabamba_2018_539a21d0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1988720
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_cochabamba_2018_539a21d0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 179683
      sha256: "8ec93a3b1ae9d7ca3e436b4774deca218be1cc002a84be6285c6af29089ebe72"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_cochabamba_2018_539a21d0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_cochabamba_2018_539a21d0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_cochabamba_2018_539a21d0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.005742, -18.681806, -64.234106, -15.779917]
---

# Asociación de Gobiernos Autónomos Municipales de Cochabamba (AMDECO), Bolivia (2018)

La Asociación de Gobiernos Autónomos Municipales de Cochabamba (AMDECO), conformada por 5 regiones y 47 municipios. Región Metropolitana (comprende 7 Gobiernos Municipales: Cochabamba, Colcapirhua, Quillacollo, Sacaba, Sipe Sipe, Tiquipaya y Vinto). Región Valles (15 Municipios: Punata, Capinota, Santivañez, Arani, Villa Rivero, Cliza, Toco, Tolata, Tarata, Anzaldo, Sacabamba, Arbieto, Tacahi, Villa Gualberto Villarroel - Cuchumuela y San Benito). Región Trópico ( 6 Municipios: Entre Ríos, Shinahota, Colomi, Puerto Villarroel, Villa Tunari y Chimoré). Región Cono Sur (11 Municipios: Vacas, Tiraque, Alalay, Mizque, Aiquile, Vila Vila, Pojo, Omereque, Totora, Pocoma y Pasorapa). Región Andina (8 Municipios: Bolivar, Cocapata, Independencia, Morochata, Tapacarí, Sicaya y Arque). La misión de AMDECO es: Representar los intereses de los Gobiernos Autónomos Municipales del Departamento de Cochabamba y fortalecer sus capacidades de gestión municipal para el desarrollo local y de su Autonomía. Los límites municipales solo son de carácter referencial. Información obtenida de AMDECO a julio del 2018.

## Ficha técnica

- **Capa original:** `geonode:region_cochabamba_2018_539a21d0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_region_cochabamba_2018_539a21d0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_cochabamba_2018_539a21d0)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-67.005742, -18.681806, -64.234106, -15.779917]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_cochabamba_2018_539a21d0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_cochabamba_2018_539a21d0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_cochabamba_2018_539a21d0`).
[^metadata]: Metadatos de geonode:region_cochabamba_2018_539a21d0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_cochabamba_2018_539a21d0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_cochabamba_2018_539a21d0/datapackage.json`).
